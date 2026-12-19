// ============================================================
// EdgeWatt - ARIES v3.0 Full 8-State NILM Classifier + OLED
// Board: VEGA ARIES v3.0 (THEJAS32)
// Sensor: SCT-013 on Analog Pin A0
// Display: I2C SSD1306 OLED on SDA-0 / SCL-0 (Address 0x3C)
//
// Per-Appliance Cumulative Energy Tracking:
//   Units (kWh) = (Wattage * Hours) / 1000
//   Device capacities (nominal):
//     BULB     = 9 W
//     CHARGER  = 15 W
//     IRON BOX = 800 W
//   Each appliance's units are stored in its own variable and
//   continue accumulating every time it is switched back ON.
// ============================================================

#include <Arduino.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <math.h>
#include <stdio.h>

TwoWire Wire(0);  // ARIES v3.0 I2C-0 (SDA-0 / SCL-0)

// ---- OLED Config ----
#define SCREEN_WIDTH  128
#define SCREEN_HEIGHT 64   // Change to 32 if using a 128x32 OLED
#define OLED_RESET    -1
#define OLED_ADDR     0x3C
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);
bool oledOk = false;

// ---- Sampling Config ----
const int ADC_PIN = A0;
const unsigned long WINDOW_MS = 400;    // ~20 AC cycles at 50 Hz (free-running)
const int MAX_SAMPLES = 2000;

// ---- Classifier Config ----
const double IRON_RMS_THRESHOLD = 50.0; // Empty gap ~22 to 145 counts
const int CONFIRM_WINDOWS = 3;          // Anti-flicker debounce (~1.2 s)
const double REJECT_ZSCORE = 8.0;       // Ignore extreme switching outliers

// ---- Device Capacities (Nominal Watts) ----
const double W_BULB    = 9.0;
const double W_CHARGER = 15.0;
const double W_IRON    = 800.0;

struct ClassCentroid {
  const char* name;
  double rmsMean;
  double rmsStd;
  double ppMean;
  double ppStd;
  bool ironOn;
  bool bulbOn;
  bool chargerOn;
};

// Fingerprints from DATA_ALL_labeled.csv (2,410 clean windows)
const ClassCentroid CLASSES[] = {
  // ---- IRON OFF (4 states) ----
/* { "NO_LOAD",            0.191, 0.20,   1.022, 0.50, false, false, false },
  { "BULB",               1.622, 0.20,   5.002, 0.50, false, true,  false },
  { "CHARGER",            4.045, 0.50,  32.172, 3.00, false, false, true  },
  { "BULB+CHARGER",       5.152, 0.45,  37.159, 4.11, false, true,  true  }, */

 // ---- IRON OFF (4 states) ----
  { "NO_LOAD",            0.191, 0.20,   1.022, 0.50, false, false, false },
  { "BULB",               1.622, 0.20,   5.002, 0.50, false, true,  false },
  { "CHARGER",            4.045, 0.50,  32.172, 3.00, false, false, true  },
  { "BULB+CHARGER",       4.860, 0.40,  27.200, 2.50, false, true,  true  },


  // ---- IRON ON (4 states) ----
  { "IRON",             160.581, 1.80, 435.073, 2.95, true,  false, false },
  { "BULB+IRON",        162.908, 1.87, 441.887, 2.79, true,  true,  false },
  { "CHARGER+IRON",     164.573, 1.00, 462.712, 4.78, true,  false, true  },
  { "BULB+CHARGER+IRON",169.216, 1.22, 478.065, 4.02, true,  true,  true  }
};
const int NUM_CLASSES = sizeof(CLASSES) / sizeof(CLASSES[0]);

// ---- State Tracking ----
int confirmedIdx = 0;   // Starts at NO_LOAD
int candidateIdx = -1;
int candidateCount = 0;

unsigned long lastOledMs = 0;
int lastDrawnIdx = -1;

// ---- Persistent Per-Appliance Unit Counters (kWh) ----
double bulbUnits    = 0.0;
double chargerUnits = 0.0;
double ironUnits    = 0.0;

unsigned long loadOnSeconds = 0;
unsigned long lastEnergyMs = 0;
double residualMs = 0.0;

struct Features {
  int count;
  double avg;
  double pp;
  double rms;
};

String formatHMS(unsigned long totalSec) {
  unsigned long h = totalSec / 3600;
  unsigned long m = (totalSec % 3600) / 60;
  unsigned long s = totalSec % 60;
  if (h > 99) h = 99;
  char buf[10];
  snprintf(buf, sizeof(buf), "%02lu:%02lu:%02lu", h, m, s);
  return String(buf);
}

void updateApplianceUnits(const ClassCentroid& c, unsigned long elapsedMs) {
  double elapsedHours = (double)elapsedMs / 3600000.0;

  if (c.bulbOn)    bulbUnits    += (W_BULB    * elapsedHours) / 1000.0;
  if (c.chargerOn) chargerUnits += (W_CHARGER * elapsedHours) / 1000.0;
  if (c.ironOn)    ironUnits    += (W_IRON    * elapsedHours) / 1000.0;

  if (c.bulbOn || c.chargerOn || c.ironOn) {
    residualMs += elapsedMs;
    if (residualMs >= 1000.0) {
      unsigned long addSec = (unsigned long)(residualMs / 1000.0);
      loadOnSeconds += addSec;
      residualMs -= addSec * 1000.0;
    }
  }
}

Features readWindow() {
  static int buf[MAX_SAMPLES];
  int count = 0;
  unsigned long startMs = millis();

  while ((millis() - startMs < WINDOW_MS) && (count < MAX_SAMPLES)) {
    buf[count++] = analogRead(ADC_PIN);
  }

  Features f = {count, 0, 0, 0};
  if (count < 2) return f;

  double sum = 0;
  int mn = buf[0], mx = buf[0];
  for (int i = 0; i < count; i++) {
    int v = buf[i];
    sum += v;
    if (v < mn) mn = v;
    if (v > mx) mx = v;
  }

  double avg = sum / count;
  double sqSum = 0;
  for (int i = 0; i < count; i++) {
    double d = buf[i] - avg;
    sqSum += d * d;
  }

  f.avg = avg;
  f.pp  = (double)(mx - mn);
  f.rms = sqrt(sqSum / count);
  return f;
}

int classifyAll(const Features& f, double& bestDist) {
  // Hard NO_LOAD gate
  if (f.rms < 0.8 && f.pp < 3.5) {
    bestDist = 0.0;
    return 0; // NO_LOAD
  }

  bool ironBranch = (f.rms > IRON_RMS_THRESHOLD);
  int bestIdx = -1;
  bestDist = 999999.0;

  for (int i = 0; i < NUM_CLASSES; i++) {
    if (CLASSES[i].ironOn != ironBranch) continue;

    double zRms = (f.rms - CLASSES[i].rmsMean) / CLASSES[i].rmsStd;
    double zPp  = (f.pp  - CLASSES[i].ppMean)  / CLASSES[i].ppStd;
    double dist = sqrt(zRms * zRms + zPp * zPp);

    if (dist < bestDist) {
      bestDist = dist;
      bestIdx = i;
    }
  }

  if (bestDist > REJECT_ZSCORE) return -1; // Outlier / transition
  return bestIdx;
}

void updateState(int detectedIdx) {
  if (detectedIdx < 0 || detectedIdx == confirmedIdx) {
    candidateIdx = -1;
    candidateCount = 0;
    return;
  }

  if (detectedIdx != candidateIdx) {
    candidateIdx = detectedIdx;
    candidateCount = 1;
  } else {
    candidateCount++;
  }

  if (candidateCount >= CONFIRM_WINDOWS) {
    confirmedIdx = candidateIdx;
    candidateIdx = -1;
    candidateCount = 0;
  }
}

void drawOLED(const ClassCentroid& c) {
  if (!oledOk) return;

  double totalUnits = bulbUnits + chargerUnits + ironUnits;

  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);
  display.setTextSize(1);

  // Header: Combined Units (kWh)
  display.setCursor(0, 0);
  display.print("TOTAL: ");
  display.print(totalUnits, 5);
  display.print(" U");
  display.drawLine(0, 10, 127, 10, SSD1306_WHITE);

  // Active loads with each appliance's cumulative Units (kWh)
  int y = 14;
  if (!c.bulbOn && !c.chargerOn && !c.ironOn) {
    display.setCursor(0, y);
    display.println("NO LOAD");
  } else {
    if (c.bulbOn) {
      display.setCursor(0, y);
      display.print("BULB   : ");
      display.print(bulbUnits, 5);
      display.println(" U");
      y += 10;
    }
    if (c.chargerOn) {
      display.setCursor(0, y);
      display.print("CHARGER: ");
      display.print(chargerUnits, 5);
      display.println(" U");
      y += 10;
    }
    if (c.ironOn) {
      display.setCursor(0, y);
      display.print("IRON   : ");
      display.print(ironUnits, 5);
      display.println(" U");
      y += 10;
    }
  }

  // Footer: Active ON Time (128x64 only)
  if (SCREEN_HEIGHT >= 64) {
    display.drawLine(0, 46, 127, 46, SSD1306_WHITE);
    display.setCursor(0, 50);
    display.print("TIME: ");
    display.print(formatHMS(loadOnSeconds));
  }

  display.display();
}

void setup() {
  Serial.begin(115200);
  delay(500);

  Wire.begin();
  oledOk = display.begin(SSD1306_SWITCHCAPVCC, OLED_ADDR);
  if (!oledOk) {
    Serial.println("WARN: OLED init failed (0x3C). Continuing with Serial only.");
  } else {
    display.ssd1306_command(SSD1306_SETCONTRAST);
    display.ssd1306_command(0x30); // Lower contrast to reduce supply ripple
    display.clearDisplay();
    display.setTextColor(SSD1306_WHITE);
    display.setTextSize(1);
    display.setCursor(0, 10);
    display.println("EdgeWatt NILM");
    display.println("Units: 0.00000 U");
    display.display();
    delay(1000);
  }

  bulbUnits    = 0.0;
  chargerUnits = 0.0;
  ironUnits    = 0.0;
  loadOnSeconds = 0;
  residualMs = 0.0;
  lastEnergyMs = millis();

  Serial.println("count,rms,pp,confirmed,bulb_U,charger_U,iron_U,total_U,on_time");
}

void loop() {
  Features f = readWindow();

  unsigned long now = millis();
  unsigned long elapsedMs = now - lastEnergyMs;
  lastEnergyMs = now;

  double bestDist = 0.0;
  int detectedIdx = classifyAll(f, bestDist);
  updateState(detectedIdx);

  const ClassCentroid& active = CLASSES[confirmedIdx];
  updateApplianceUnits(active, elapsedMs);
  double totalUnits = bulbUnits + chargerUnits + ironUnits;

  Serial.print(f.count); Serial.print(",");
  Serial.print(f.rms, 2); Serial.print(",");
  Serial.print(f.pp, 1);  Serial.print(",");
  Serial.print(active.name); Serial.print(",");
  Serial.print(bulbUnits, 6); Serial.print(",");
  Serial.print(chargerUnits, 6); Serial.print(",");
  Serial.print(ironUnits, 6); Serial.print(",");
  Serial.print(totalUnits, 6); Serial.print(",");
  Serial.println(formatHMS(loadOnSeconds));

  if ((confirmedIdx != lastDrawnIdx) || (now - lastOledMs >= 1000)) {
    drawOLED(active);
    lastOledMs = now;
    lastDrawnIdx = confirmedIdx;
  }
}
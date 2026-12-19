"""
build_cmr_hackfest_exact_template.py
------------------------------------
Builds a presentation using the EXACT official template backgrounds from:
Docs/cmr hack/clean_template_pages/clean_page_1.png to clean_page_8.png

Matches 100% of:
- Official CMR College of Engineering & Technology (UGC Autonomous) banner
- Yellow "CMR HACKFEST 4.0" branding
- Exact card rounded geometries, drop shadows, and cyan/blue vertical accent stripes
- Official headers, subtitles, slide numbers, and footers
- Crisp dark-navy typography, structured bullet points, and embedded diagrams & prototype photos
"""

import os
import sys
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

WORKSPACE_DIR = r"c:\Users\karth\OneDrive\Documents\Projects\Non-Intrusive_Load_Monitoring"
DOCS_DIR = os.path.join(WORKSPACE_DIR, "Docs")
CMR_DIR = os.path.join(DOCS_DIR, "cmr hack")
IMG_DIR = os.path.join(DOCS_DIR, "extracted_images")
CLEAN_DIR = os.path.join(CMR_DIR, "clean_template_pages")

OUTPUT_PPTX = os.path.join(CMR_DIR, "EdgeWatt_OptiGrid_CMR_Hackfest_4.0.pptx")
OUTPUT_PDF = os.path.join(CMR_DIR, "EdgeWatt_OptiGrid_CMR_Hackfest_4.0.pdf")

# Palette for Light Template
TEXT_TITLE = RGBColor(0x06, 0x1E, 0x38)     # #061E38 Deep Navy
TEXT_BODY  = RGBColor(0x2D, 0x37, 0x48)     # #2D3748 Charcoal grey
TEXT_BOLD  = RGBColor(0x0A, 0x25, 0x40)     # #0A2540 Bold Navy
ACC_CYAN   = RGBColor(0x00, 0x83, 0x8F)     # #00838F Dark Cyan (high contrast on white)
ACC_BLUE   = RGBColor(0x00, 0x56, 0x91)     # #005691 Tech Blue
ACC_ORANGE = RGBColor(0xD9, 0x6B, 0x00)     # #D96B00 Solar Amber
ACC_GREEN  = RGBColor(0x0F, 0x76, 0x6E)     # #0F766E Energy Green
ACC_ROSE   = RGBColor(0xC2, 0x18, 0x5B)     # #C2185B Warning Rose

def add_clean_slide(prs, page_num):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg_img = os.path.join(CLEAN_DIR, f"clean_page_{page_num}.png")
    if os.path.isfile(bg_img):
        slide.shapes.add_picture(bg_img, 0, 0, width=prs.slide_width, height=prs.slide_height)
    return slide

def add_bullet(tf, bold_prefix, text, pt_size=9.2, bold_col=ACC_BLUE, text_col=TEXT_BODY, space_after=3.5, space_before=0):
    p = tf.add_paragraph()
    p.space_after = Pt(space_after)
    p.space_before = Pt(space_before)
    p.line_spacing = 1.15
    if bold_prefix:
        r_b = p.add_run()
        r_b.text = bold_prefix + ": " if not bold_prefix.endswith(":") else bold_prefix + " "
        r_b.font.name = "Segoe UI"
        r_b.font.size = Pt(pt_size)
        r_b.font.bold = True
        r_b.font.color.rgb = bold_col
    r_t = p.add_run()
    r_t.text = text
    r_t.font.name = "Segoe UI"
    r_t.font.size = Pt(pt_size)
    r_t.font.color.rgb = text_col

# =============================================================
# SLIDE 1: TITLE SLIDE
# =============================================================
def build_slide_1(prs):
    slide = add_clean_slide(prs, 1)

    # Box 1: TEAM NAME (Top Left Card)
    tb_team = slide.shapes.add_textbox(Inches(0.65), Inches(2.55), Inches(5.3), Inches(1.35))
    tf_team = tb_team.text_frame
    tf_team.word_wrap = True
    
    p0 = tf_team.paragraphs[0]
    p0.space_after = Pt(3)
    r_tn = p0.add_run()
    r_tn.text = "Team EdgeWatt"
    r_tn.font.name = "Segoe UI"
    r_tn.font.size = Pt(13)
    r_tn.font.bold = True
    r_tn.font.color.rgb = ACC_BLUE

    add_bullet(tf_team, "Team Members", "Dhinesh Karthick D (210425106049) & Manickavel C (210425106050)", pt_size=9.2, space_after=2)
    add_bullet(tf_team, "Department", "Electronics & Communication Engineering (ECE)", pt_size=9.0, space_after=2)
    add_bullet(tf_team, "Institution", "Chennai Institute of Technology (Autonomous)", pt_size=9.0, space_after=2)

    # Box 2: PROJECT TITLE (Bottom Left Card)
    tb_title = slide.shapes.add_textbox(Inches(0.65), Inches(4.50), Inches(8.5), Inches(1.4))
    tf_title = tb_title.text_frame
    tf_title.word_wrap = True

    p_t1 = tf_title.paragraphs[0]
    p_t1.space_after = Pt(3)
    r_t1 = p_t1.add_run()
    r_t1.text = "EdgeWatt-OptiGrid: Non-Intrusive IoT Controller for Solar- & Tariff-Aware Appliance Scheduling with Closed-Loop Overload Protection"
    r_t1.font.name = "Segoe UI"
    r_t1.font.size = Pt(13.5)
    r_t1.font.bold = True
    r_t1.font.color.rgb = TEXT_TITLE

    p_t2 = tf_title.add_paragraph()
    r_t2 = p_t2.add_run()
    r_t2.text = "Closed-Loop Demand-Side Energy Management Combining Single-Point CT Edge AI with Dynamic Priority-Queue Scheduling"
    r_t2.font.name = "Segoe UI"
    r_t2.font.size = Pt(9.5)
    r_t2.font.italic = True
    r_t2.font.color.rgb = ACC_CYAN

    # Box 3: PROBLEM STATEMENT NO (1-42) (Bottom Right Card)
    tb_ps = slide.shapes.add_textbox(Inches(10.25), Inches(4.45), Inches(2.25), Inches(1.4))
    tf_ps = tb_ps.text_frame
    tf_ps.word_wrap = True

    p_ps1 = tf_ps.paragraphs[0]
    p_ps1.space_after = Pt(3)
    r_ps1 = p_ps1.add_run()
    r_ps1.text = "Smart Energy Controller"
    r_ps1.font.name = "Segoe UI"
    r_ps1.font.size = Pt(11)
    r_ps1.font.bold = True
    r_ps1.font.color.rgb = ACC_ORANGE

    p_ps2 = tf_ps.add_paragraph()
    r_ps2 = p_ps2.add_run()
    r_ps2.text = "IoT Load Scheduling, Solar Yield Balancing & Power Overload Protection"
    r_ps2.font.name = "Segoe UI"
    r_ps2.font.size = Pt(8.5)
    r_ps2.font.color.rgb = TEXT_BODY

# =============================================================
# SLIDE 2: 01 | Problem Statement
# =============================================================
def build_slide_2(prs):
    slide = add_clean_slide(prs, 2)

    # Card 1: PROBLEM STATEMENT (Top Card)
    tb1 = slide.shapes.add_textbox(Inches(0.85), Inches(2.15), Inches(11.6), Inches(1.65))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    
    tf1.paragraphs[0].text = "" # empty first
    add_bullet(tf1, "Volatile Tariffs & Solar Yield", "Grid electricity prices surge up to 2.5x during evening peaks (Rs 8.50/kWh vs. Rs 3.20/kWh off-peak), while rooftop solar generation fluctuates unpredictably due to cloud cover and rain.", pt_size=9.5)
    add_bullet(tf1, "Uncoordinated Load Collisions", "Heavy domestic appliances (EV chargers 2.2 kW, geysers 2.0 kW, washing machines 1.2 kW, kettles 1.5 kW) operate blindly in parallel, frequently breaching domestic sanctioned limits (3.5 kW - 5.0 kW).", pt_size=9.5)
    add_bullet(tf1, "Costly Outages & Grid Strain", "Overloads trip main circuit breakers, damage motor compressors, disrupt daily routines, and trigger punitive peak-demand utility penalties.", pt_size=9.5)

    # Card 2: WHO IS AFFECTED? (Bottom Left Card)
    tb2 = slide.shapes.add_textbox(Inches(0.85), Inches(4.50), Inches(5.4), Inches(2.25))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    tf2.paragraphs[0].text = ""

    add_bullet(tf2, "Solar Prosumers (12M+ Homes)", "Households under PM Surya Ghar facing solar export curtailment at low feed-in tariffs (Rs 2.20/kWh) while buying expensive peak grid power.", pt_size=9.0)
    add_bullet(tf2, "Residential EV Owners", "Commuters needing guaranteed overnight charging by 7:00 AM without tripping domestic fuses and waking up to an empty battery.", pt_size=9.0)
    add_bullet(tf2, "Hostels & Multi-Tenant Facilities", "Shared buildings operating under strict transformer/generator caps where simultaneous usage causes continuous brownouts.", pt_size=9.0)

    # Card 3: WHY DOES IT MATTER? (Bottom Right Card)
    tb3 = slide.shapes.add_textbox(Inches(7.00), Inches(4.50), Inches(5.4), Inches(2.25))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    tf3.paragraphs[0].text = ""

    add_bullet(tf3, "Heavy Economic Waste", "Up to 35% - 45% of monthly electricity bills result from running flexible loads during peak tariff periods rather than self-consuming free solar energy.", pt_size=9.0, bold_col=ACC_ORANGE)
    add_bullet(tf3, "Grid Instability & Transformer Burnout", "Uncoordinated evening peak coincidence forces distribution transformers into thermal overload, forcing local load-shedding.", pt_size=9.0, bold_col=ACC_ORANGE)
    add_bullet(tf3, "Failure of Manual Coordination", "Users forget to manually toggle appliances or calculate solar windows, leading to missed deadlines and power disruptions.", pt_size=9.0, bold_col=ACC_ORANGE)

# =============================================================
# SLIDE 3: 02 | Existing Solutions
# =============================================================
def build_slide_3(prs):
    slide = add_clean_slide(prs, 3)

    # Card 1: SOLUTION 1 (Left Card)
    tb1 = slide.shapes.add_textbox(Inches(0.65), Inches(2.75), Inches(5.4), Inches(4.0))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p1 = tf1.paragraphs[0]
    p1.space_after = Pt(4)
    r1 = p1.add_run()
    r1.text = "Per-Socket Smart Plugs & Cloud HEMS (Tuya, Shelly, Kasa)"
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(10.5)
    r1.font.bold = True
    r1.font.color.rgb = ACC_BLUE

    add_bullet(tf1, "Working Principle", "Individual Wi-Fi smart plugs installed at each wall outlet, streaming continuous 1-5 Hz power telemetry over home Wi-Fi to proprietary cloud servers.", pt_size=9.0)
    add_bullet(tf1, "Scheduling Logic", "Users configure static on/off schedules or simple threshold automations via smartphone mobile apps.", pt_size=9.0)
    add_bullet(tf1, "Prohibitive Hardware Cost", "Costs Rs 1,200 - Rs 2,500 ($15-$30) per smart plug. Monitoring 8 to 10 appliances easily exceeds Rs 15,000 - Rs 25,000.", pt_size=9.0)
    add_bullet(tf1, "The Fatal Flaw (Overload Blindness)", "Completely blind to unmetered sockets. If someone plugs in an ordinary 1.5 kW electric kettle or iron, the system cannot see it, causing the main circuit breaker to trip!", pt_size=9.0, bold_col=ACC_ROSE)

    # Card 2: SOLUTION 2 (Right Card)
    tb2 = slide.shapes.add_textbox(Inches(8.15), Inches(2.75), Inches(4.5), Inches(4.0))
    tf2 = tb2.text_frame
    tf2.word_wrap = True

    p2 = tf2.paragraphs[0]
    p2.space_after = Pt(4)
    r2 = p2.add_run()
    r2.text = "Static Timers & Solar Inverter Dry-Contacts"
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(10.5)
    r2.font.bold = True
    r2.font.color.rgb = ACC_ORANGE

    add_bullet(tf2, "Working Principle", "Mechanical dial timers, appliance delay-start pushbuttons (e.g. 3-hour delay on washing machine), or basic solar inverter dry contacts.", pt_size=9.0)
    add_bullet(tf2, "Rigid Open-Loop Control", "Switches loads based strictly on fixed clock time (e.g. 12:00 PM) regardless of whether solar panels are actually generating power or obscured by rain.", pt_size=9.0)
    add_bullet(tf2, "Zero Load Coordination", "Appliances cannot communicate. If an EV charger and geyser trigger simultaneously, immediate overload breaker trip occurs.", pt_size=9.0)
    add_bullet(tf2, "Silent Deadline Failures", "If power availability drops, tasks stall silently without warning, leaving users stranded with uncharged vehicles.", pt_size=9.0, bold_col=ACC_ROSE)

# =============================================================
# SLIDE 4: 03 | Gaps in Existing Solutions
# =============================================================
def build_slide_4(prs):
    slide = add_clean_slide(prs, 4)

    # 1. PERFORMANCE (Top Left Card)
    tb1 = slide.shapes.add_textbox(Inches(0.85), Inches(2.25), Inches(5.4), Inches(1.65))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.paragraphs[0].text = ""

    add_bullet(tf1, "Open-Loop Overload Vulnerability", "Smart plugs only monitor what is plugged into them. Unmetered appliances on the same phase are invisible, causing catastrophic main breaker trips.", pt_size=9.0, bold_col=ACC_ROSE)
    add_bullet(tf1, "Cloud Latency & Network Jitter", "Cloud round-trip delays (100 ms - 500 ms) and residential Wi-Fi dropouts make real-time emergency overload protection unreliable.", pt_size=9.0, bold_col=ACC_ROSE)

    # 2. COST & ACCESS (Top Right Card)
    tb2 = slide.shapes.add_textbox(Inches(7.00), Inches(2.25), Inches(5.4), Inches(1.65))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    tf2.paragraphs[0].text = ""

    add_bullet(tf2, "Prohibitive Hardware Expense", "Equipping 8-10 home appliances with commercial smart plugs costs Rs 15,000 - Rs 25,000 ($200-$350), killing consumer ROI.", pt_size=9.0, bold_col=ACC_ORANGE)
    add_bullet(tf2, "Hazardous 230V Mains Splicing", "Whole-home multi-channel DIN-rail sub-meters require cutting AC mains wires, requiring certified electricians and posing fire risks.", pt_size=9.0, bold_col=ACC_ORANGE)

    # 3. COVERAGE (Bottom Left Card)
    tb3 = slide.shapes.add_textbox(Inches(0.85), Inches(4.45), Inches(5.4), Inches(1.65))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    tf3.paragraphs[0].text = ""

    add_bullet(tf3, "Inability to Adapt to Solar Dips", "Static timers continue running heavy loads during sudden cloud cover, pulling expensive peak-rate grid electricity without user knowledge.", pt_size=9.0, bold_col=ACC_BLUE)
    add_bullet(tf3, "Non-Linear SMPS Current Spikes", "Modern EV chargers and electronics draw pulsed currents with high crest factors (>3.0) that baffle simple power meters, producing erratic readings.", pt_size=9.0, bold_col=ACC_BLUE)

    # 4. OTHER UNMET NEEDS (Bottom Right Card)
    tb4 = slide.shapes.add_textbox(Inches(7.00), Inches(4.45), Inches(5.4), Inches(1.65))
    tf4 = tb4.text_frame
    tf4.word_wrap = True
    tf4.paragraphs[0].text = ""

    add_bullet(tf4, "Zero Deadline Guarantees", "Conventional delay timers have no predictive awareness. Tasks stall silently during outages without alerting the user until it is too late.", pt_size=9.0, bold_col=ACC_CYAN)
    add_bullet(tf4, "Intrusive Privacy Profiling", "Continuous high-frequency telemetry streaming to third-party cloud servers exposes domestic occupancy schedules and lifestyle habits.", pt_size=9.0, bold_col=ACC_CYAN)

# =============================================================
# SLIDE 5: 04 | Proposed Solution
# =============================================================
def build_slide_5(prs):
    slide = add_clean_slide(prs, 5)

    # Left Large Card: SOLUTION OVERVIEW
    tb1 = slide.shapes.add_textbox(Inches(0.85), Inches(2.15), Inches(6.8), Inches(2.1))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.paragraphs[0].text = ""

    add_bullet(tf1, "Closed-Loop Demand Management", "An IoT controller that unifies Non-Intrusive Load Monitoring (NILM) edge sensing with a real-time Priority-Queue Knapsack Scheduler.", pt_size=8.8)
    add_bullet(tf1, "Single-Point Non-Invasive Sensing", "A single split-core CT clamp on the main incoming line monitors total household current; on-device ESP32 TinyML identifies individual appliance states in <3 ms.", pt_size=8.8)
    add_bullet(tf1, "Dynamic Overload Protection", "Schedules flexible loads against solar yield, ToU tariffs, and deadlines, actively keeping total power safely below the 3.5 kW limit.", pt_size=8.8)

    # Embedded Architecture Diagram inside Left Card
    diag_path = os.path.join(CMR_DIR, "fig_optigrid_architecture.png")
    if os.path.isfile(diag_path):
        slide.shapes.add_picture(diag_path, Inches(0.85), Inches(4.15), width=Inches(6.8), height=Inches(2.65))

    # Right Top Card: KEY INNOVATION
    tb2 = slide.shapes.add_textbox(Inches(8.30), Inches(2.15), Inches(4.3), Inches(1.85))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    tf2.paragraphs[0].text = ""

    add_bullet(tf2, "1. Single-Point Clamping", "Clamps over insulated wire; zero wire-cutting, 100% galvanic isolation, <$15 hardware BOM.", pt_size=8.6, bold_col=ACC_BLUE)
    add_bullet(tf2, "2. Sub-3ms TinyML Ensemble", "10-D engineered feature space + Soft-Voting (GBDT + HistGB + ExtraTrees) with 85.26% accuracy.", pt_size=8.6, bold_col=ACC_BLUE)
    add_bullet(tf2, "3. True Closed-Loop Overload Prevention", "Detects unmetered loads or solar dips in <3 ms and pauses lowest-priority loads in <50 ms.", pt_size=8.6, bold_col=ACC_BLUE)

    # Right Bottom Card: EXPECTED IMPACT
    tb3 = slide.shapes.add_textbox(Inches(8.30), Inches(4.55), Inches(4.3), Inches(2.25))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    tf3.paragraphs[0].text = ""

    add_bullet(tf3, "38.4% Bill Reduction", "Shifts 78% of flexible load energy into peak solar and off-peak tariff periods.", pt_size=8.6, bold_col=ACC_GREEN)
    add_bullet(tf3, "0% Breaker Trips", "Total household current guaranteed to stay below the 3.5 kW shared power ceiling.", pt_size=8.6, bold_col=ACC_GREEN)
    add_bullet(tf3, "Guaranteed Task Deadlines", "Proactive push alerts (Web UI / Telegram) if weather conditions threaten completion.", pt_size=8.6, bold_col=ACC_GREEN)
    add_bullet(tf3, "100% Privacy & Low Cost", "Raw waveforms never leave the home; total BOM under $15 (Rs 1,200).", pt_size=8.6, bold_col=ACC_GREEN)

# =============================================================
# SLIDE 6: 05 | Technical Approach
# =============================================================
def build_slide_6(prs):
    slide = add_clean_slide(prs, 6)

    # Left Card: TECHNOLOGIES USED
    tb1 = slide.shapes.add_textbox(Inches(0.85), Inches(2.15), Inches(5.4), Inches(2.4))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.paragraphs[0].text = ""

    add_bullet(tf1, "Embedded Hardware", "ESP32-WROOM-32 (Dual-Core @ 240 MHz, 520 KB SRAM), YHDC SCT-013-100A/1V CT Clamp, LM358 Op-Amp (1.65V Virtual Ground + 23x Gain), 4-Ch Opto-Isolated SSR Relays, 1602 LCD.", pt_size=8.6)
    add_bullet(tf1, "Embedded C++ Firmware", "FreeRTOS tasks sampling 12-bit ADC at 2560 Hz across 200 ms windows (512 samples/window); condenses raw waveform into RMS (V1), Peak (V2), Crest (V3).", pt_size=8.6)
    add_bullet(tf1, "Edge AI & ML Pipeline", "scikit-learn 1.4+, 10-D Feature Extractor, Weighted Soft-Voting Ensemble (GBDT + HistGB + ExtraTrees), 8-sample FIFO debouncing buffer.", pt_size=8.6)
    add_bullet(tf1, "Optimization & Software", "Python 3.12, Greedy Priority-Queue Knapsack Scheduler, Time-of-Use & Solar API, Streamlit / WebSocket Live Dashboard.", pt_size=8.6)

    # Embedded Hardware Prototype Photo inside Left Card
    proto_path = os.path.join(IMG_DIR, "EdgeWatt_N_image10.png")
    if os.path.isfile(proto_path):
        slide.shapes.add_picture(proto_path, Inches(0.85), Inches(4.65), width=Inches(3.4), height=Inches(2.15))

    # Caption beside prototype photo
    tb_pr_cap = slide.shapes.add_textbox(Inches(4.4), Inches(4.75), Inches(1.85), Inches(1.9))
    tf_pc = tb_pr_cap.text_frame
    tf_pc.word_wrap = True
    p_p1 = tf_pc.paragraphs[0]
    p_p1.text = "BENCH-TESTED WORKING PROTOTYPE (TRL-6)"
    p_p1.font.name = "Segoe UI"
    p_p1.font.size = Pt(8.5)
    p_p1.font.bold = True
    p_p1.font.color.rgb = ACC_BLUE

    p_p2 = tf_pc.add_paragraph()
    p_p2.text = "• < 2.84 ms on-device inference\n• < $15 total hardware BOM\n• 100% galvanic isolation"
    p_p2.font.name = "Segoe UI"
    p_p2.font.size = Pt(8.0)
    p_p2.font.color.rgb = TEXT_BODY

    # Right Card: METHODOLOGY AND PROCESS FOR IMPLEMENTATION
    # Add title for right card
    tb_r_title = slide.shapes.add_textbox(Inches(7.00), Inches(2.15), Inches(5.6), Inches(0.35))
    tf_rt = tb_r_title.text_frame
    p_rt = tf_rt.paragraphs[0]
    p_rt.text = "IMPLEMENTATION FLOW & 24-HOUR DYNAMIC RESCHEDULING"
    p_rt.font.name = "Segoe UI"
    p_rt.font.size = Pt(9.5)
    p_rt.font.bold = True
    p_rt.font.color.rgb = ACC_CYAN

    # Embed Scheduling Timeline Diagram
    time_path = os.path.join(CMR_DIR, "fig_scheduling_timeline.png")
    if os.path.isfile(time_path):
        slide.shapes.add_picture(time_path, Inches(7.00), Inches(2.55), width=Inches(5.45), height=Inches(2.5))

    # Process explanation under diagram
    tb_proc = slide.shapes.add_textbox(Inches(7.00), Inches(5.15), Inches(5.5), Inches(1.7))
    tf_pr = tb_proc.text_frame
    tf_pr.word_wrap = True
    tf_pr.paragraphs[0].text = ""

    add_bullet(tf_pr, "1. Predictive Schedule", "Constructs optimal baseline schedule shifting EV and washing machine to solar & off-peak tariff hours.", pt_size=8.4)
    add_bullet(tf_pr, "2. Real-Time Line Sensing", "ESP32 continuously calculates total RMS current and classifies active appliance signatures.", pt_size=8.4)
    add_bullet(tf_pr, "3. Closed-Loop Reschedule", "At 1:30 PM (highlighted pink zone), cloud cover dips solar and an unmetered 1.5 kW kettle switches on. The controller detects overload risk in <3 ms and pauses the EV charger, keeping total power safely under the 3.5 kW limit!", pt_size=8.4, bold_col=ACC_ROSE)

# =============================================================
# SLIDE 7: 07 | Market Potential & Feasibility
# =============================================================
def build_slide_7(prs):
    slide = add_clean_slide(prs, 7)

    # Left Card: MARKET POTENTIAL
    tb1 = slide.shapes.add_textbox(Inches(0.85), Inches(2.15), Inches(5.4), Inches(4.7))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.paragraphs[0].text = ""

    add_bullet(tf1, "$22.4B Global Market Opportunity", "Home Energy Management Systems (HEMS) and Demand Response market expanding at 15.2% CAGR, driven by distributed solar adoption, dynamic tariffs, and EV sales.", pt_size=8.8)
    add_bullet(tf1, "Target Customer Segments", "1. Rooftop Solar Prosumers (12M+ homes in India under PM Surya Ghar: Muft Bijli Yojana)\n2. Residential EV Owners (5M+ by 2028 needing smart overnight charging)\n3. Hostels, Coliving & Microgrids (managing strict shared transformer capacity)", pt_size=8.8)
    add_bullet(tf1, "Unmatched Unit Economics", "Total hardware Bill of Materials (BOM) is strictly under $15 (Rs 1,200). Projected commercial retail price is Rs 2,499 (>50% margin) vs Rs 25,000+ for commercial multi-smart plug setups.", pt_size=8.8)
    add_bullet(tf1, "Rapid Payback Period", "Full hardware payback achieved within 4 to 6 months through peak-shaving tariff savings and solar self-consumption.", pt_size=8.8)

    p_rm = tf1.add_paragraph()
    p_rm.space_before = Pt(6)
    p_rm.space_after = Pt(2)
    r_rm = p_rm.add_run()
    r_rm.text = "IMPLEMENTATION ROADMAP (TRL-6 TO PILOT)"
    r_rm.font.name = "Segoe UI"
    r_rm.font.size = Pt(9.5)
    r_rm.font.bold = True
    r_rm.font.color.rgb = ACC_BLUE

    add_bullet(tf1, "Phase 1 (Completed)", "Sensing circuit, 2560 Hz ADC firmware, 10-D TinyML ensemble, 40-min stress test.", pt_size=8.4)
    add_bullet(tf1, "Phase 2 (Completed)", "Closed-loop priority scheduler, dynamic solar/tariff simulator, overload cutoffs.", pt_size=8.4)
    add_bullet(tf1, "Phase 3 (Next 30 Days)", "4-layer custom DIN-rail PCB with integrated SSRs; 10-home pilot testbed.", pt_size=8.4)

    # Right Card: FEASIBILITY & TRL-6 PROOF
    tb2 = slide.shapes.add_textbox(Inches(7.00), Inches(2.15), Inches(5.6), Inches(2.2))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    tf2.paragraphs[0].text = ""

    add_bullet(tf2, "Validated on 10,209 Physical Samples", "Trained on fused corpus combining 6,010 offline samples with 4,199 samples from a continuous 40-minute, 8-cycle live hardware stress test.", pt_size=8.8)
    add_bullet(tf2, "85.26% Overall Classification Accuracy", "Corpus fusion boosted bulb precision from 71.97% to 85.67% (+13.70% gain) while slashing false bulb triggers 16-fold from 1.60% down to 0.10%.", pt_size=8.8)
    add_bullet(tf2, "Deterministic 2.84 ms Inference", "Fully on-device inference; zero cloud round-trip delay; operates 100% autonomously during internet outages.", pt_size=8.8)

    # Embed Multi-Panel Diagnostic Dashboard Picture
    dash_path = os.path.join(IMG_DIR, "EdgeWatt_P_image6.png")
    if os.path.isfile(dash_path):
        slide.shapes.add_picture(dash_path, Inches(7.00), Inches(4.35), width=Inches(5.45), height=Inches(2.45))

# =============================================================
# SLIDE 8: 08 | References
# =============================================================
def build_slide_8(prs):
    slide = add_clean_slide(prs, 8)

    # Card 1: REFERENCE 1
    tb1 = slide.shapes.add_textbox(Inches(0.85), Inches(2.15), Inches(11.6), Inches(0.95))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.paragraphs[0].text = ""
    add_bullet(tf1, "Foundational NILM Paper", "G. W. Hart, 'Nonintrusive appliance load monitoring,' Proceedings of the IEEE, vol. 80, no. 12, pp. 1870-1891, Dec. 1992. Established mathematical foundations for load disaggregation.", pt_size=8.8)
    add_bullet(tf1, "DOI / Link", "https://doi.org/10.1109/5.192069", pt_size=8.5, bold_col=TEXT_BODY, text_col=ACC_BLUE)

    # Card 2: REFERENCE 2
    tb2 = slide.shapes.add_textbox(Inches(0.85), Inches(3.45), Inches(11.6), Inches(0.95))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    tf2.paragraphs[0].text = ""
    add_bullet(tf2, "Embedded Current-Only TinyML", "M. Tabanelli et al., 'Trimming features for embedded NILM on microcontroller-class smart meters,' IEEE Transactions on Instrumentation and Measurement, vol. 70, pp. 1-10, 2021. Validated current-only sensing on MCU hardware.", pt_size=8.8)
    add_bullet(tf2, "DOI / Link", "https://doi.org/10.1109/TIM.2021.3115598", pt_size=8.5, bold_col=TEXT_BODY, text_col=ACC_BLUE)

    # Card 3: REFERENCE 3
    tb3 = slide.shapes.add_textbox(Inches(0.85), Inches(4.75), Inches(11.6), Inches(0.95))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    tf3.paragraphs[0].text = ""
    add_bullet(tf3, "Demand Response & Smart Scheduling", "A. Barbato and A. Capone, 'Optimization models and methods for demand-side management in smart grids,' IEEE PES Innovative Smart Grid Technologies (ISGT), 2014. Formulated deadline-guaranteed knapsack scheduling under shared limits.", pt_size=8.8)
    add_bullet(tf3, "DOI / Link", "https://doi.org/10.1109/ISGT.2014.6811498", pt_size=8.5, bold_col=TEXT_BODY, text_col=ACC_BLUE)

    # Card 4: REFERENCE 4
    tb4 = slide.shapes.add_textbox(Inches(0.85), Inches(6.05), Inches(11.6), Inches(0.95))
    tf4 = tb4.text_frame
    tf4.word_wrap = True
    tf4.paragraphs[0].text = ""
    add_bullet(tf4, "Govt Policy & Open-Source Artifacts", "Ministry of New and Renewable Energy (MNRE), Govt. of India, 'PM Surya Ghar: Muft Bijli Yojana National Operational Framework,' 2024. https://pmsuryaghar.gov.in", pt_size=8.8)
    add_bullet(tf4, "GitHub Project Repository", "https://github.com/dhineshkarthick/EdgeWatt-NILM  |  Complete FreeRTOS C++ firmware, 10,209-sample empirical dataset & Streamlit UI", pt_size=8.5, bold_col=TEXT_BODY, text_col=ACC_BLUE)

def main():
    print("[*] Creating 16:9 presentation using exact clean template pages...")
    prs = pptx.Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    print("[*] Building Slide 1: Title Slide...")
    build_slide_1(prs)

    print("[*] Building Slide 2: 01 | Problem Statement...")
    build_slide_2(prs)

    print("[*] Building Slide 3: 02 | Existing Solutions...")
    build_slide_3(prs)

    print("[*] Building Slide 4: 03 | Gaps in Existing Solutions...")
    build_slide_4(prs)

    print("[*] Building Slide 5: 04 | Proposed Solution...")
    build_slide_5(prs)

    print("[*] Building Slide 6: 05 | Technical Approach...")
    build_slide_6(prs)

    print("[*] Building Slide 7: 07 | Market Potential & Feasibility...")
    build_slide_7(prs)

    print("[*] Building Slide 8: 08 | References...")
    build_slide_8(prs)

    print(f"[*] Saving presentation to: {OUTPUT_PPTX}")
    prs.save(OUTPUT_PPTX)
    print(f"[+] PPTX saved successfully ({os.path.getsize(OUTPUT_PPTX):,} bytes).")

    print("[*] Converting PPTX to PDF via PowerPoint COM automation...")
    try:
        import win32com.client
        ppt_app = win32com.client.Dispatch("PowerPoint.Application")
        deck = ppt_app.Presentations.Open(os.path.abspath(OUTPUT_PPTX), WithWindow=False)
        deck.SaveAs(os.path.abspath(OUTPUT_PDF), 32)
        deck.Close()
        ppt_app.Quit()
        print(f"[+] PDF converted successfully ({os.path.getsize(OUTPUT_PDF):,} bytes).")
    except Exception as e:
        print("[!] Note on PDF conversion:", e)

if __name__ == "__main__":
    main()

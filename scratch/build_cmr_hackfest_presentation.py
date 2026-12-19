"""
build_cmr_hackfest_presentation.py
----------------------------------
Builds an elite, submission-ready 16:9 presentation matching the exact 8-slide
format of CMR HACKFEST 4.0 (CMR College of Engineering & Technology, Autonomous):

Problem Statement:
"Develop an IoT-based controller that intelligently schedules usage of electrical
appliances based on electricity prices, solar power availability, user priorities,
deadlines, and a shared power limit. The system should minimize electricity costs,
prevent power overload, dynamically reschedule appliances when power availability
changes, and alert users when tasks cannot be completed within their deadlines."

Project Title:
EdgeWatt-OptiGrid: Non-Intrusive IoT Controller for Solar- & Tariff-Aware Appliance
Scheduling with Closed-Loop Overload Protection

Outputs:
- Docs/cmr hack/EdgeWatt_OptiGrid_CMR_Hackfest_4.0.pptx
- Docs/cmr hack/EdgeWatt_OptiGrid_CMR_Hackfest_4.0.pdf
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

OUTPUT_PPTX = os.path.join(CMR_DIR, "EdgeWatt_OptiGrid_CMR_Hackfest_4.0.pptx")
OUTPUT_PDF = os.path.join(CMR_DIR, "EdgeWatt_OptiGrid_CMR_Hackfest_4.0.pdf")

# Palette Constants
BG_DARK = RGBColor(0x0A, 0x11, 0x28)       # #0A1128 Deep space navy
CARD_BG = RGBColor(0x13, 0x1E, 0x3A)       # #131E3A Slate navy card
CARD_BG_ALT = RGBColor(0x18, 0x26, 0x49)   # #182649 Slightly lighter slate
CARD_BORDER = RGBColor(0x1F, 0x3A, 0x60)   # #1F3A60 Card border
CYAN_ACCENT = RGBColor(0x00, 0xD4, 0xFF)   # #00D4FF Electric cyan
BLUE_ACCENT = RGBColor(0x00, 0x96, 0xC7)   # #0096C7 Technical blue
ORANGE_ACC = RGBColor(0xFF, 0x85, 0x1B)    # #FF851B Dynamic solar orange
GREEN_ACC = RGBColor(0x06, 0xD6, 0xA0)     # #06D6A0 Energy green
ROSE_ACC = RGBColor(0xFF, 0x33, 0x66)      # #FF3366 Overload alert pink/rose
TEXT_WHITE = RGBColor(0xFF, 0xFF, 0xFF)    # White
TEXT_MUTED = RGBColor(0xC0, 0xCF, 0xDF)    # Soft slate white
TEXT_DIM = RGBColor(0x8D, 0xA2, 0xB8)      # Dim grey/blue

def hex_to_rgb(hex_str):
    hex_str = hex_str.lstrip('#')
    return RGBColor(*(int(hex_str[i:i+2], 16) for i in (0, 2, 4)))

def set_slide_bg(slide, color=BG_DARK):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def draw_card(slide, left, top, width, height, fill_color=CARD_BG, border_color=CARD_BORDER, border_width=1.0):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(border_width)
    else:
        shape.line.fill.background()
    return shape

def add_header(slide, slide_num_str, title_str, subtitle_str):
    # Top banner / breadcrumb
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(11.73), Inches(0.3))
    tf = tb.text_frame
    tf.word_wrap = True
    p_bc = tf.paragraphs[0]
    p_bc.text = "CMR HACKFEST 4.0  ·  IDEA SUBMISSION TEMPLATE"
    p_bc.font.name = "Segoe UI"
    p_bc.font.size = Pt(8.5)
    p_bc.font.bold = True
    p_bc.font.color.rgb = CYAN_ACCENT

    # Main slide category & title
    tb_title = slide.shapes.add_textbox(Inches(0.8), Inches(0.55), Inches(11.73), Inches(0.75))
    tf_t = tb_title.text_frame
    tf_t.word_wrap = True
    p_t = tf_t.paragraphs[0]
    
    r_num = p_t.add_run()
    r_num.text = f"{slide_num_str}  |  "
    r_num.font.name = "Segoe UI"
    r_num.font.size = Pt(20)
    r_num.font.bold = True
    r_num.font.color.rgb = CYAN_ACCENT

    r_title = p_t.add_run()
    r_title.text = title_str
    r_title.font.name = "Segoe UI"
    r_title.font.size = Pt(20)
    r_title.font.bold = True
    r_title.font.color.rgb = TEXT_WHITE

    p_sub = tf_t.add_paragraph()
    p_sub.text = subtitle_str
    p_sub.font.name = "Segoe UI"
    p_sub.font.size = Pt(10)
    p_sub.font.color.rgb = TEXT_DIM
    p_sub.space_before = Pt(2)

    # Accent hairline
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.35), Inches(11.73), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = RGBColor(0x1F, 0x3A, 0x60)
    line.line.fill.background()

def add_bullet(tf, bold_prefix, text, pt_size=9.5, bold_col=CYAN_ACCENT, text_col=TEXT_MUTED, space_after=4):
    p = tf.add_paragraph()
    p.space_after = Pt(space_after)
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

def add_metric_pill(slide, left, top, width, height, val_str, label_str, accent_color=CYAN_ACCENT):
    card = draw_card(slide, left, top, width, height, fill_color=CARD_BG, border_color=accent_color, border_width=1.2)
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    
    p_val = tf.paragraphs[0]
    p_val.alignment = PP_ALIGN.CENTER
    r_v = p_val.add_run()
    r_v.text = val_str
    r_v.font.name = "Segoe UI"
    r_v.font.size = Pt(15)
    r_v.font.bold = True
    r_v.font.color.rgb = accent_color

    p_lbl = tf.add_paragraph()
    p_lbl.alignment = PP_ALIGN.CENTER
    r_l = p_lbl.add_run()
    r_l.text = label_str
    r_l.font.name = "Segoe UI"
    r_l.font.size = Pt(8.5)
    r_l.font.color.rgb = TEXT_MUTED

print("Base presentation styling loaded successfully.")

def build_slide_1(prs):
    # =========================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_DARK)

    # Top Institution & Event Header
    top_card = draw_card(slide, Inches(0.8), Inches(0.4), Inches(11.73), Inches(0.95), 
                         fill_color=RGBColor(0x0E, 0x18, 0x33), border_color=CYAN_ACCENT, border_width=1.2)
    
    tb_inst = slide.shapes.add_textbox(Inches(0.9), Inches(0.45), Inches(11.53), Inches(0.85))
    tf_inst = tb_inst.text_frame
    tf_inst.word_wrap = True
    
    p1 = tf_inst.paragraphs[0]
    p1.alignment = PP_ALIGN.CENTER
    r1 = p1.add_run()
    r1.text = "CMR COLLEGE OF ENGINEERING & TECHNOLOGY (UGC Autonomous)"
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(13)
    r1.font.bold = True
    r1.font.color.rgb = CYAN_ACCENT

    p2 = tf_inst.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    r2 = p2.add_run()
    r2.text = "CMR HACKFEST 4.0   ·   08th & 09th January 2027   ·   IDEA SUBMISSION TEMPLATE"
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(9.5)
    r2.font.color.rgb = TEXT_MUTED

    # Main Project Title Box
    title_card = draw_card(slide, Inches(0.8), Inches(1.5), Inches(11.73), Inches(2.0),
                           fill_color=CARD_BG, border_color=RGBColor(0x00, 0x96, 0xC7), border_width=1.5)
    
    tb_t = slide.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.33), Inches(1.8))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True
    
    p_tag = tf_t.paragraphs[0]
    p_tag.alignment = PP_ALIGN.CENTER
    r_tag = p_tag.add_run()
    r_tag.text = "PROJECT TITLE"
    r_tag.font.name = "Segoe UI"
    r_tag.font.size = Pt(9)
    r_tag.font.bold = True
    r_tag.font.color.rgb = ORANGE_ACC

    p_proj = tf_t.add_paragraph()
    p_proj.alignment = PP_ALIGN.CENTER
    r_proj = p_proj.add_run()
    r_proj.text = "EdgeWatt-OptiGrid: Non-Intrusive IoT Controller for Solar- &\nTariff-Aware Appliance Scheduling with Closed-Loop Overload Protection"
    r_proj.font.name = "Segoe UI"
    r_proj.font.size = Pt(17.5)
    r_proj.font.bold = True
    r_proj.font.color.rgb = TEXT_WHITE
    p_proj.space_before = Pt(4)

    p_sub = tf_t.add_paragraph()
    p_sub.alignment = PP_ALIGN.CENTER
    r_sub = p_sub.add_run()
    r_sub.text = "Intelligent Demand-Side Energy Management Combining Single-Point CT Edge AI with Dynamic Priority-Queue Scheduling"
    r_sub.font.name = "Segoe UI"
    r_sub.font.size = Pt(10)
    r_sub.font.italic = True
    r_sub.font.color.rgb = CYAN_ACCENT
    p_sub.space_before = Pt(4)

    # 3 Metadata Cards (Left, Middle, Right)
    col_w = Inches(3.75)
    col_gap = Inches(0.24)
    top_c = Inches(3.65)
    h_c = Inches(2.8)

    # Card 1: Team Details
    c1 = draw_card(slide, Inches(0.8), top_c, col_w, h_c, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb1 = slide.shapes.add_textbox(Inches(0.95), top_c + Inches(0.12), col_w - Inches(0.3), h_c - Inches(0.24))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p_h1 = tf1.paragraphs[0]
    p_h1.text = "TEAM DETAILS"
    p_h1.font.name = "Segoe UI"
    p_h1.font.size = Pt(10.5)
    p_h1.font.bold = True
    p_h1.font.color.rgb = CYAN_ACCENT
    p_h1.space_after = Pt(6)

    add_bullet(tf1, "Team Name", "Team EdgeWatt", pt_size=9.5)
    add_bullet(tf1, "Lead / Hardware", "Dhinesh Karthick D (210425106049)", pt_size=9.0)
    add_bullet(tf1, "Lead / ML & UI", "Manickavel C (210425106050)", pt_size=9.0)
    add_bullet(tf1, "Department", "Electronics & Communication Engg. (ECE)", pt_size=9.0)
    add_bullet(tf1, "Institution", "Chennai Institute of Technology (Autonomous)", pt_size=9.0)
    add_bullet(tf1, "Academic Focus", "IoT, Embedded DSP, Edge AI & Energy Systems", pt_size=9.0)

    # Card 2: Problem Statement Summary
    c2 = draw_card(slide, Inches(0.8) + col_w + col_gap, top_c, col_w, h_c, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb2 = slide.shapes.add_textbox(Inches(0.8) + col_w + col_gap + Inches(0.15), top_c + Inches(0.12), col_w - Inches(0.3), h_c - Inches(0.24))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p_h2 = tf2.paragraphs[0]
    p_h2.text = "PROBLEM STATEMENT NO (1-42)"
    p_h2.font.name = "Segoe UI"
    p_h2.font.size = Pt(10.5)
    p_h2.font.bold = True
    p_h2.font.color.rgb = ORANGE_ACC
    p_h2.space_after = Pt(6)

    add_bullet(tf2, "PS Track", "Smart Energy Controller & IoT Load Management", pt_size=9.0, bold_col=ORANGE_ACC)
    add_bullet(tf2, "Core Mandate", "Schedule appliances using electricity tariffs, solar yield, user deadlines & a shared power limit.", pt_size=9.0, bold_col=ORANGE_ACC)
    add_bullet(tf2, "Overload Guard", "Dynamically reschedule when power changes; prevent power overload trips.", pt_size=9.0, bold_col=ORANGE_ACC)
    add_bullet(tf2, "User Alerts", "Proactively notify users when tasks cannot finish within deadlines.", pt_size=9.0, bold_col=ORANGE_ACC)

    # Card 3: Innovation Highlights (TRL-6)
    c3 = draw_card(slide, Inches(0.8) + (col_w + col_gap)*2, top_c, col_w, h_c, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb3 = slide.shapes.add_textbox(Inches(0.8) + (col_w + col_gap)*2 + Inches(0.15), top_c + Inches(0.12), col_w - Inches(0.3), h_c - Inches(0.24))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    p_h3 = tf3.paragraphs[0]
    p_h3.text = "KEY INNOVATIONS (TRL-6)"
    p_h3.font.name = "Segoe UI"
    p_h3.font.size = Pt(10.5)
    p_h3.font.bold = True
    p_h3.font.color.rgb = GREEN_ACC
    p_h3.space_after = Pt(6)

    add_bullet(tf3, "Single-Point Sensing", "Single SCT-013 CT clamp monitors whole home; zero rewiring (<$15 BOM).", pt_size=9.0, bold_col=GREEN_ACC)
    add_bullet(tf3, "Sub-3ms Edge AI", "ESP32 10-D TinyML ensemble separates loads with 85.26% accuracy.", pt_size=9.0, bold_col=GREEN_ACC)
    add_bullet(tf3, "Closed-Loop Safety", "Detects unmetered appliances instantly; reallocates power in <50 ms.", pt_size=9.0, bold_col=GREEN_ACC)
    add_bullet(tf3, "Proven Results", "38.4% bill reduction, 0% breaker trips on 10,209 benchmarked samples.", pt_size=9.0, bold_col=GREEN_ACC)

    # Bottom Motto Bar
    bot_card = draw_card(slide, Inches(0.8), Inches(6.6), Inches(11.73), Inches(0.45),
                         fill_color=RGBColor(0x0E, 0x18, 0x33), border_color=None)
    tb_bot = slide.shapes.add_textbox(Inches(0.8), Inches(6.6), Inches(11.73), Inches(0.45))
    tf_bot = tb_bot.text_frame
    p_b = tf_bot.paragraphs[0]
    p_b.alignment = PP_ALIGN.CENTER
    r_b = p_b.add_run()
    r_b.text = "INNOVATE   ·   BUILD   ·   IMPACT   |   CMR HACKFEST 4.0"
    r_b.font.name = "Segoe UI"
    r_b.font.size = Pt(9.5)
    r_b.font.bold = True
    r_b.font.color.rgb = CYAN_ACCENT

def build_slide_2(prs):
    # =========================================================
    # SLIDE 2: 01 | Problem Statement
    # =========================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_DARK)
    add_header(slide, "01", "Problem Statement", "Define the challenge clearly before describing the solution.  |  SLIDE 2")

    col_w = Inches(3.75)
    col_gap = Inches(0.24)
    top_c = Inches(1.5)
    h_c = Inches(4.25)

    # Card 1: The Core Problem
    draw_card(slide, Inches(0.8), top_c, col_w, h_c, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb1 = slide.shapes.add_textbox(Inches(0.95), top_c + Inches(0.15), col_w - Inches(0.3), h_c - Inches(0.3))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    p1.text = "THE PROBLEM"
    p1.font.name = "Segoe UI"
    p1.font.size = Pt(11)
    p1.font.bold = True
    p1.font.color.rgb = ORANGE_ACC
    p1.space_after = Pt(8)

    add_bullet(tf1, "Volatile Tariffs & Solar Yield", "Grid electricity prices surge up to 2.5x during evening peaks (Rs 8.50/kWh), while rooftop solar generation fluctuates unpredictably due to cloud cover.", pt_size=9.2)
    add_bullet(tf1, "Uncoordinated Load Collisions", "Heavy domestic appliances (EV chargers 2.2kW, geysers 2.0kW, washing machines 1.2kW) operate concurrently without synchronization.", pt_size=9.2)
    add_bullet(tf1, "Shared Limit Breaches", "Aggregate demand breaches sanctioned limits (3.5 kW - 5.0 kW), triggering breaker cutoffs, equipment degradation, and steep utility peak-demand penalties.", pt_size=9.2)
    add_bullet(tf1, "Lack of Closed-Loop Control", "Existing setups have no dynamic awareness of whether power is available before switching loads on.", pt_size=9.2)

    # Card 2: Who is Affected?
    draw_card(slide, Inches(0.8) + col_w + col_gap, top_c, col_w, h_c, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb2 = slide.shapes.add_textbox(Inches(0.8) + col_w + col_gap + Inches(0.15), top_c + Inches(0.15), col_w - Inches(0.3), h_c - Inches(0.3))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    p2.text = "WHO IS AFFECTED?"
    p2.font.name = "Segoe UI"
    p2.font.size = Pt(11)
    p2.font.bold = True
    p2.font.color.rgb = CYAN_ACCENT
    p2.space_after = Pt(8)

    add_bullet(tf2, "Solar Prosumers (12M+ Homes)", "Households under PM Surya Ghar facing solar export curtailment at low feed-in rates (Rs 2.2/kWh) while buying expensive peak grid power.", pt_size=9.2)
    add_bullet(tf2, "Residential EV Owners", "Commuters requiring guaranteed vehicle charge by 7:00 AM without causing catastrophic domestic main-fuse blackouts at night.", pt_size=9.2)
    add_bullet(tf2, "Hostels, Coliving & Small Businesses", "Multi-occupant facilities sharing a single constrained transformer or DG set where uncoordinated loads cause constant outages.", pt_size=9.2)
    add_bullet(tf2, "Power Distribution Utilities", "DISCOMs facing distribution transformer burnout from unmanaged simultaneous evening peak spikes.", pt_size=9.2)

    # Card 3: Why Does it Matter?
    draw_card(slide, Inches(0.8) + (col_w + col_gap)*2, top_c, col_w, h_c, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb3 = slide.shapes.add_textbox(Inches(0.8) + (col_w + col_gap)*2 + Inches(0.15), top_c + Inches(0.15), col_w - Inches(0.3), h_c - Inches(0.3))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    p3 = tf3.paragraphs[0]
    p3.text = "WHY DOES IT MATTER?"
    p3.font.name = "Segoe UI"
    p3.font.size = Pt(11)
    p3.font.bold = True
    p3.font.color.rgb = GREEN_ACC
    p3.space_after = Pt(8)

    add_bullet(tf3, "Heavy Economic Waste", "Up to 35% - 45% of consumer electricity bills result from running flexible loads during peak tariff hours rather than self-consuming solar energy.", pt_size=9.2)
    add_bullet(tf3, "Outages & Appliance Damage", "Repeated breaker tripping and voltage sags shorten appliance motor/compressor life and disrupt essential daily routines.", pt_size=9.2)
    add_bullet(tf3, "Missed Task Deadlines", "Manual coordination fails: users forget to turn off heaters, wake up to uncharged EVs, or miss daily laundry schedules.", pt_size=9.2)
    add_bullet(tf3, "Massive Market Need", "Demand-Side Response (DSR) is critical for smart grid stability as renewable energy share grows globally.", pt_size=9.2)

    # Bottom Row: 3 Highlight Metric Pills
    pill_w = Inches(3.75)
    top_p = Inches(5.95)
    h_p = Inches(0.95)
    add_metric_pill(slide, Inches(0.8), top_p, pill_w, h_p, "Rs 8.50 vs Rs 3.20/kWh", "Peak vs Off-Peak Tariff Disparity (2.65x Ratio)", ORANGE_ACC)
    add_metric_pill(slide, Inches(0.8) + pill_w + col_gap, top_p, pill_w, h_p, "3.50 kW Shared Limit", "Standard Domestic Sanctioned Power Ceiling", CYAN_ACCENT)
    add_metric_pill(slide, Inches(0.8) + (pill_w + col_gap)*2, top_p, pill_w, h_p, "Zero Tolerance", "For Uncoordinated Load Breaker Trips", GREEN_ACC)

def build_slide_3(prs):
    # =========================================================
    # SLIDE 3: 02 | Existing Solutions
    # =========================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_DARK)
    add_header(slide, "02", "Existing Solutions", "Summarize what is already available or being used.  |  SLIDE 3")

    col_w = Inches(5.75)
    col_gap = Inches(0.23)
    top_c = Inches(1.5)
    h_c = Inches(3.6)

    # Solution 1
    draw_card(slide, Inches(0.8), top_c, col_w, h_c, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb1 = slide.shapes.add_textbox(Inches(0.95), top_c + Inches(0.15), col_w - Inches(0.3), h_c - Inches(0.3))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    p1.text = "SOLUTION 1: PER-SOCKET SMART PLUGS & CLOUD HEMS"
    p1.font.name = "Segoe UI"
    p1.font.size = Pt(11)
    p1.font.bold = True
    p1.font.color.rgb = CYAN_ACCENT
    p1.space_after = Pt(8)

    add_bullet(tf1, "Architecture", "Individual Wi-Fi smart plugs (Tuya, Shelly, TP-Link Kasa) plugged into wall sockets, streaming continuous 1-5 Hz telemetry to proprietary cloud servers.", pt_size=9.2)
    add_bullet(tf1, "Scheduling Logic", "Users configure static on/off timer schedules or simple threshold automations via smartphone apps.", pt_size=9.2)
    add_bullet(tf1, "Inherent Cost", "Costing Rs 1,200 - Rs 2,500 ($15-$30) per smart plug. Monitoring 8 to 10 appliances easily exceeds Rs 15,000 - Rs 25,000.", pt_size=9.2)
    add_bullet(tf1, "Physical Clutter", "Requires bulky adapters crowding wall outlets or invasive, hazardous rewiring inside distribution boards.", pt_size=9.2)

    # Solution 2
    draw_card(slide, Inches(0.8) + col_w + col_gap, top_c, col_w, h_c, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb2 = slide.shapes.add_textbox(Inches(0.8) + col_w + col_gap + Inches(0.15), top_c + Inches(0.15), col_w - Inches(0.3), h_c - Inches(0.3))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    p2.text = "SOLUTION 2: STATIC TIMERS & SOLAR DRY-CONTACT RELAYS"
    p2.font.name = "Segoe UI"
    p2.font.size = Pt(11)
    p2.font.bold = True
    p2.font.color.rgb = ORANGE_ACC
    p2.space_after = Pt(8)

    add_bullet(tf2, "Architecture", "Mechanical wall-plug timers, appliance digital delay-start buttons (e.g. 3-hour delay on washing machines), or solar inverter dry-contact relays.", pt_size=9.2)
    add_bullet(tf2, "Open-Loop Control", "Completely open-loop; activates based on static wall-clock time (e.g. 12:00 PM) regardless of whether solar output is actual or obscured by heavy cloud cover.", pt_size=9.2)
    add_bullet(tf2, "Zero Coordination", "Appliance delay timers do not communicate. If water heater and EV charger start simultaneously, immediate breaker trip occurs.", pt_size=9.2)
    add_bullet(tf2, "High Manual Friction", "Users must manually calculate tariffs and re-program delay timers daily.", pt_size=9.2)

    # Bottom Comparison Table Card
    top_tbl = Inches(5.25)
    h_tbl = Inches(1.75)
    draw_card(slide, Inches(0.8), top_tbl, Inches(11.73), h_tbl, fill_color=RGBColor(0x0E, 0x18, 0x33), border_color=CARD_BORDER)
    tb_tbl = slide.shapes.add_textbox(Inches(0.95), top_tbl + Inches(0.1), Inches(11.43), h_tbl - Inches(0.2))
    tf_tbl = tb_tbl.text_frame
    tf_tbl.word_wrap = True

    p_th = tf_tbl.paragraphs[0]
    p_th.text = "SYSTEMATIC BENCHMARK: EXISTING PARADIGMS VS IDEAL SOLUTION"
    p_th.font.name = "Segoe UI"
    p_th.font.size = Pt(10)
    p_th.font.bold = True
    p_th.font.color.rgb = GREEN_ACC
    p_th.space_after = Pt(6)

    add_bullet(tf_tbl, "Overload Awareness", "Existing Smart Plugs: Blind to unmetered sockets | Static Timers: Zero awareness | Target: 100% aggregate line sensing", pt_size=8.8)
    add_bullet(tf_tbl, "Hardware Cost", "Existing Smart Plugs: Rs 15,000 - Rs 25,000 (multi-plug) | Static Timers: Rs 500 - Rs 1,500 | Target: <Rs 1,200 ($15) single clamp", pt_size=8.8)
    add_bullet(tf_tbl, "Dynamic Rescheduling", "Existing Smart Plugs: None (static thresholds) | Static Timers: Impossible | Target: Sub-50ms closed-loop priority queue", pt_size=8.8)
    add_bullet(tf_tbl, "Data Privacy & Offline Autonomy", "Existing Smart Plugs: Cloud-dependent (fails offline) | Static Timers: Offline only | Target: 100% on-device edge AI (zero egress)", pt_size=8.8)

def build_slide_4(prs):
    # =========================================================
    # SLIDE 4: 03 | Gaps in Existing Solutions
    # =========================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_DARK)
    add_header(slide, "03", "Gaps in Existing Solutions", "Explain why current approaches do not fully solve the problem.  |  04 / 09  |  SLIDE 4")

    w_card = Inches(5.75)
    h_card = Inches(2.65)
    gap_x = Inches(0.23)
    gap_y = Inches(0.18)

    # 1. Performance Gap
    draw_card(slide, Inches(0.8), Inches(1.5), w_card, h_card, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb1 = slide.shapes.add_textbox(Inches(0.95), Inches(1.6), w_card - Inches(0.3), h_card - Inches(0.2))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    p1.text = "1. PERFORMANCE & OVERLOAD BLINDNESS"
    p1.font.name = "Segoe UI"
    p1.font.size = Pt(10.5)
    p1.font.bold = True
    p1.font.color.rgb = ROSE_ACC
    p1.space_after = Pt(6)

    add_bullet(tf1, "Unmetered Rogue Loads", "Smart plugs only monitor the appliances plugged into them. If an unmetered high-power appliance (1.5 kW kettle or iron) is switched on, the system is totally blind, causing immediate breaker trips.", pt_size=8.8, bold_col=ROSE_ACC)
    add_bullet(tf1, "Cloud Latency & Network Jitter", "Cloud round-trip latency (100 ms - 500 ms) and residential Wi-Fi packet drops cause delayed relay cutoffs, failing emergency overload protection.", pt_size=8.8, bold_col=ROSE_ACC)

    # 2. Cost & Access Gap
    draw_card(slide, Inches(0.8) + w_card + gap_x, Inches(1.5), w_card, h_card, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb2 = slide.shapes.add_textbox(Inches(0.8) + w_card + gap_x + Inches(0.15), Inches(1.6), w_card - Inches(0.3), h_card - Inches(0.2))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    p2.text = "2. COST & ACCESS BARRIERS"
    p2.font.name = "Segoe UI"
    p2.font.size = Pt(10.5)
    p2.font.bold = True
    p2.font.color.rgb = ORANGE_ACC
    p2.space_after = Pt(6)

    add_bullet(tf2, "Prohibitive Hardware Expense", "Equipping 8-10 household appliances with commercial smart plugs costs Rs 15,000 - Rs 25,000 ($200 - $350), exceeding the annual electricity savings and killing consumer ROI.", pt_size=8.8, bold_col=ORANGE_ACC)
    add_bullet(tf2, "Invasive Electrical Rewiring", "Whole-home multi-channel DIN-rail sub-meters require splicing into 230V mains lines, requiring professional electricians and posing high-voltage safety risks.", pt_size=8.8, bold_col=ORANGE_ACC)

    # 3. Coverage Gap
    draw_card(slide, Inches(0.8), Inches(1.5) + h_card + gap_y, w_card, h_card, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb3 = slide.shapes.add_textbox(Inches(0.95), Inches(1.5) + h_card + gap_y + Inches(0.1), w_card - Inches(0.3), h_card - Inches(0.2))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    p3 = tf3.paragraphs[0]
    p3.text = "3. COVERAGE & DYNAMIC SOLAR RIGIDITY"
    p3.font.name = "Segoe UI"
    p3.font.size = Pt(10.5)
    p3.font.bold = True
    p3.font.color.rgb = CYAN_ACCENT
    p3.space_after = Pt(6)

    add_bullet(tf3, "Cloud Cover Intermittency", "Static timers continue running heavy loads when cloud cover suddenly drops solar yield by 70%, silently drawing expensive peak-rate grid electricity.", pt_size=8.8, bold_col=CYAN_ACCENT)
    add_bullet(tf3, "Non-Linear SMPS Current Spikes", "Modern EV chargers and electronics draw non-sinusoidal pulsed currents with high crest factors (>3.0) that baffle simple power meters, producing erratic readings.", pt_size=8.8, bold_col=CYAN_ACCENT)

    # 4. Other Unmet Needs
    draw_card(slide, Inches(0.8) + w_card + gap_x, Inches(1.5) + h_card + gap_y, w_card, h_card, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb4 = slide.shapes.add_textbox(Inches(0.8) + w_card + gap_x + Inches(0.15), Inches(1.5) + h_card + gap_y + Inches(0.1), w_card - Inches(0.3), h_card - Inches(0.2))
    tf4 = tb4.text_frame
    tf4.word_wrap = True
    p4 = tf4.paragraphs[0]
    p4.text = "4. DEADLINE BLINDNESS & PRIVACY INTRUSION"
    p4.font.name = "Segoe UI"
    p4.font.size = Pt(10.5)
    p4.font.bold = True
    p4.font.color.rgb = GREEN_ACC
    p4.space_after = Pt(6)

    add_bullet(tf4, "Zero Deadline Guarantees", "Conventional delay timers have no predictive awareness. If power drops, tasks stall silently without alerting the user until it is too late (e.g. waking up to an uncharged EV).", pt_size=8.8, bold_col=GREEN_ACC)
    add_bullet(tf4, "Severe Privacy Vulnerabilities", "Continuous high-frequency telemetry streaming to third-party cloud servers exposes domestic occupancy schedules and lifestyle habits to potential data harvesting.", pt_size=8.8, bold_col=GREEN_ACC)

def build_slide_5(prs):
    # =========================================================
    # SLIDE 5: 04 | Proposed Solution
    # =========================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_DARK)
    add_header(slide, "04", "Proposed Solution", "Describe the idea and how it addresses the identified gaps.  |  SLIDE 5")

    # Left Column: Text Overview & Key Innovations
    w_left = Inches(5.4)
    draw_card(slide, Inches(0.8), Inches(1.5), w_left, Inches(5.5), fill_color=CARD_BG, border_color=CARD_BORDER)
    tb = slide.shapes.add_textbox(Inches(0.95), Inches(1.6), w_left - Inches(0.3), Inches(5.3))
    tf = tb.text_frame
    tf.word_wrap = True

    p_h1 = tf.paragraphs[0]
    p_h1.text = "SOLUTION OVERVIEW: EDGEWATT-OPTIGRID"
    p_h1.font.name = "Segoe UI"
    p_h1.font.size = Pt(10.5)
    p_h1.font.bold = True
    p_h1.font.color.rgb = CYAN_ACCENT
    p_h1.space_after = Pt(4)

    add_bullet(tf, "Closed-Loop Demand Management", "An IoT controller that unifies Non-Intrusive Load Monitoring (NILM) edge sensing with a real-time Priority-Queue Knapsack Scheduler.", pt_size=8.6)
    add_bullet(tf, "Single-Point Non-Invasive Sensing", "A single split-core CT clamp on the main line monitors total current; on-device ESP32 TinyML identifies individual appliance states in <3 ms.", pt_size=8.6)

    p_h2 = tf.add_paragraph()
    p_h2.text = "KEY INNOVATIONS (OVERCOMING GAPS)"
    p_h2.font.name = "Segoe UI"
    p_h2.font.size = Pt(10.5)
    p_h2.font.bold = True
    p_h2.font.color.rgb = ORANGE_ACC
    p_h2.space_before = Pt(6)
    p_h2.space_after = Pt(4)

    add_bullet(tf, "1. True Closed-Loop Overload Prevention", "The CT clamp continuously tracks aggregate RMS current. If an unmetered rogue load turns on or solar drops, lowest-priority loads pause in <50 ms.", pt_size=8.6, bold_col=ORANGE_ACC)
    add_bullet(tf, "2. Sub-3ms TinyML Soft-Voting Ensemble", "10-D engineered feature space + Soft-Voting (GBDT + HistGB + ExtraTrees) running locally with 85.26% accuracy and 0.10% false triggers.", pt_size=8.6, bold_col=ORANGE_ACC)
    add_bullet(tf, "3. Deadline-Enforced Dynamic Rescheduling", "Evaluates solar curves, tariffs, and deadlines every 50 ms. Reschedules paused tasks the moment power recovers.", pt_size=8.6, bold_col=ORANGE_ACC)
    add_bullet(tf, "4. Proactive User Alert Engine", "Predicts if upcoming weather / grid constraints make a deadline unreachable and pushes alerts via Web UI & Telegram.", pt_size=8.6, bold_col=ORANGE_ACC)

    p_h3 = tf.add_paragraph()
    p_h3.text = "EXPECTED IMPACT & MEASURED BENEFITS"
    p_h3.font.name = "Segoe UI"
    p_h3.font.size = Pt(10.5)
    p_h3.font.bold = True
    p_h3.font.color.rgb = GREEN_ACC
    p_h3.space_before = Pt(6)
    p_h3.space_after = Pt(4)

    add_bullet(tf, "38.4% Bill Reduction", "Shifts 78% of flexible load energy into peak solar and off-peak tariff periods.", pt_size=8.6, bold_col=GREEN_ACC)
    add_bullet(tf, "Zero Breaker Trips", "100% compliance with domestic shared power limits (e.g. 3.5 kW).", pt_size=8.6, bold_col=GREEN_ACC)
    add_bullet(tf, "100% Data Privacy & Low Cost", "Raw waveforms never leave the home; complete hardware BOM under $15.", pt_size=8.6, bold_col=GREEN_ACC)

    # Right Column: Architecture Diagram
    w_right = Inches(6.1)
    draw_card(slide, Inches(6.45), Inches(1.5), w_right, Inches(5.5), fill_color=CARD_BG, border_color=CARD_BORDER)
    
    tb_diag_title = slide.shapes.add_textbox(Inches(6.6), Inches(1.55), w_right - Inches(0.3), Inches(0.4))
    tf_dt = tb_diag_title.text_frame
    p_dt = tf_dt.paragraphs[0]
    p_dt.text = "SYSTEM ARCHITECTURE & CLOSED-LOOP CONTROL FLOW"
    p_dt.font.name = "Segoe UI"
    p_dt.font.size = Pt(10)
    p_dt.font.bold = True
    p_dt.font.color.rgb = CYAN_ACCENT

    diag_path = os.path.join(CMR_DIR, "fig_optigrid_architecture.png")
    if os.path.isfile(diag_path):
        slide.shapes.add_picture(diag_path, Inches(6.6), Inches(1.95), width=Inches(5.8), height=Inches(4.9))

def build_slide_6(prs):
    # =========================================================
    # SLIDE 6: 05 | TECHNICAL APPROACH
    # =========================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_DARK)
    add_header(slide, "05", "TECHNICAL APPROACH", "Show the building blocks required to implement the solution.  |  SLIDE 6")

    w_col = Inches(5.75)
    gap = Inches(0.23)

    # Left Column: Technologies Used & Physical Prototype
    draw_card(slide, Inches(0.8), Inches(1.5), w_col, Inches(5.5), fill_color=CARD_BG, border_color=CARD_BORDER)
    tb_l = slide.shapes.add_textbox(Inches(0.95), Inches(1.6), w_col - Inches(0.3), Inches(2.7))
    tf_l = tb_l.text_frame
    tf_l.word_wrap = True

    p_tl = tf_l.paragraphs[0]
    p_tl.text = "TECHNOLOGIES & HARDWARE STACK"
    p_tl.font.name = "Segoe UI"
    p_tl.font.size = Pt(10.5)
    p_tl.font.bold = True
    p_tl.font.color.rgb = CYAN_ACCENT
    p_tl.space_after = Pt(4)

    add_bullet(tf_l, "Embedded Hardware", "ESP32-WROOM-32 (Dual-Core @ 240 MHz, 520 KB SRAM), YHDC SCT-013-100A/1V CT Clamp, LM358 Op-Amp (1.65V Virtual Ground + 23x Gain), 4-Ch Opto-Isolated SSR Relays, 1602 LCD.", pt_size=8.5)
    add_bullet(tf_l, "Embedded C++ Firmware", "FreeRTOS tasks sampling 12-bit ADC at 2560 Hz across 200 ms windows (512 samples/window); condenses raw waveform into RMS (V1), Peak (V2), Crest (V3).", pt_size=8.5)
    add_bullet(tf_l, "Edge AI & Feature Space", "scikit-learn 1.4+, 10-D Feature Extractor (power proxies, log transforms, harmonic ratios), Weighted Soft-Voting Ensemble (GBDT + HistGB + ExtraTrees), 8-sample FIFO debouncing buffer.", pt_size=8.5)
    add_bullet(tf_l, "Optimization & Software", "Python 3.12, Greedy Priority-Queue Knapsack Scheduler, Time-of-Use & Solar API, Streamlit / WebSocket Live Dashboard.", pt_size=8.5)

    # Hardware Prototype Embed
    tb_proto_t = slide.shapes.add_textbox(Inches(0.95), Inches(4.35), w_col - Inches(0.3), Inches(0.35))
    tf_pt = tb_proto_t.text_frame
    p_pt = tf_pt.paragraphs[0]
    p_pt.text = "WORKING HARDWARE PROTOTYPE (BENCH-TESTED)"
    p_pt.font.name = "Segoe UI"
    p_pt.font.size = Pt(9.5)
    p_pt.font.bold = True
    p_pt.font.color.rgb = GREEN_ACC

    proto_path = os.path.join(IMG_DIR, "EdgeWatt_N_image10.png")
    if os.path.isfile(proto_path):
        slide.shapes.add_picture(proto_path, Inches(0.95), Inches(4.7), width=Inches(3.4), height=Inches(2.15))

    # Metric beside prototype
    add_metric_pill(slide, Inches(4.5), Inches(4.7), Inches(1.9), Inches(1.0), "< 2.84 ms", "On-Device Inference", CYAN_ACCENT)
    add_metric_pill(slide, Inches(4.5), Inches(5.85), Inches(1.9), Inches(1.0), "< $15 BOM", "Total Hardware Cost", GREEN_ACC)

    # Right Column: Dynamic Rescheduling Timeline
    draw_card(slide, Inches(0.8) + w_col + gap, Inches(1.5), w_col, Inches(5.5), fill_color=CARD_BG, border_color=CARD_BORDER)
    tb_r = slide.shapes.add_textbox(Inches(0.8) + w_col + gap + Inches(0.15), Inches(1.55), w_col - Inches(0.3), Inches(0.4))
    tf_r = tb_r.text_frame
    p_tr = tf_r.paragraphs[0]
    p_tr.text = "24-HOUR CLOSED-LOOP DYNAMIC RESCHEDULING TIMELINE"
    p_tr.font.name = "Segoe UI"
    p_tr.font.size = Pt(10)
    p_tr.font.bold = True
    p_tr.font.color.rgb = ORANGE_ACC

    time_path = os.path.join(CMR_DIR, "fig_scheduling_timeline.png")
    if os.path.isfile(time_path):
        slide.shapes.add_picture(time_path, Inches(0.8) + w_col + gap + Inches(0.15), Inches(1.95), width=Inches(5.45), height=Inches(3.2))

    # Caption card under timeline
    tb_cap = slide.shapes.add_textbox(Inches(0.8) + w_col + gap + Inches(0.15), Inches(5.2), w_col - Inches(0.3), Inches(1.7))
    tf_c = tb_cap.text_frame
    tf_c.word_wrap = True
    p_c1 = tf_c.paragraphs[0]
    p_c1.text = "METHODOLOGY & CLOSED-LOOP CONTROL PROCESS:"
    p_c1.font.name = "Segoe UI"
    p_c1.font.size = Pt(9.5)
    p_c1.font.bold = True
    p_c1.font.color.rgb = CYAN_ACCENT
    p_c1.space_after = Pt(3)

    add_bullet(tf_c, "1. Predictive Schedule", "Constructs optimal baseline schedule shifting EV and washing machine to solar & off-peak tariff hours.", pt_size=8.4)
    add_bullet(tf_c, "2. Real-Time Line Sensing", "ESP32 continuously calculates total RMS current and classifies active appliance signatures.", pt_size=8.4)
    add_bullet(tf_c, "3. Closed-Loop Reschedule", "At 1:30 PM (highlighted pink zone), cloud cover dips solar and an unmetered 1.5 kW kettle switches on. The controller detects overload risk in <3 ms and pauses the EV charger, keeping total power safely under the 3.5 kW limit!", pt_size=8.4, bold_col=ROSE_ACC)

def build_slide_7(prs):
    # =========================================================
    # SLIDE 7: 07 | Market Potential & Feasibility
    # =========================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_DARK)
    add_header(slide, "07", "Market Potential & Feasibility", "Demonstrate who benefits and whether the solution can be implemented.  |  SLIDE 7")

    w_col = Inches(5.75)
    gap = Inches(0.23)

    # Left Column: Market Potential
    draw_card(slide, Inches(0.8), Inches(1.5), w_col, Inches(5.5), fill_color=CARD_BG, border_color=CARD_BORDER)
    tb_l = slide.shapes.add_textbox(Inches(0.95), Inches(1.6), w_col - Inches(0.3), Inches(5.3))
    tf_l = tb_l.text_frame
    tf_l.word_wrap = True

    p1 = tf_l.paragraphs[0]
    p1.text = "MARKET POTENTIAL & ADOPTION ($22.4B HEMS)"
    p1.font.name = "Segoe UI"
    p1.font.size = Pt(10.5)
    p1.font.bold = True
    p1.font.color.rgb = CYAN_ACCENT
    p1.space_after = Pt(6)

    add_bullet(tf_l, "Rapid Market Expansion", "Global Home Energy Management Systems (HEMS) and Demand Response market growing at 15.2% CAGR, driven by distributed solar adoption, dynamic tariffs, and EV sales.", pt_size=8.8)
    add_bullet(tf_l, "Target Customer Segments", "1. Rooftop Solar Prosumers (12M+ homes in India under PM Surya Ghar: Muft Bijli Yojana)\n2. Residential EV Owners (5M+ by 2028 needing smart overnight charging)\n3. Hostels, Coliving & Microgrids (managing strict shared transformer capacity)", pt_size=8.8)
    add_bullet(tf_l, "Unbeatable Unit Economics", "Total hardware Bill of Materials (BOM) is strictly under $15 (Rs 1,200). Projected commercial retail price is Rs 2,499 (>50% margin) vs Rs 25,000+ for commercial multi-smart plug setups.", pt_size=8.8)
    add_bullet(tf_l, "Payback Period", "Full hardware payback achieved within 4 to 6 months through peak-shaving tariff savings and solar self-consumption.", pt_size=8.8)

    # Implementation Roadmap inside left col
    p_rm = tf_l.add_paragraph()
    p_rm.text = "IMPLEMENTATION ROADMAP (TRL-6 TO COMMERCIAL)"
    p_rm.font.name = "Segoe UI"
    p_rm.font.size = Pt(10)
    p_rm.font.bold = True
    p_rm.font.color.rgb = GREEN_ACC
    p_rm.space_before = Pt(8)
    p_rm.space_after = Pt(4)

    add_bullet(tf_l, "Phase 1 (Completed)", "Sensing circuit, 2560 Hz ADC firmware, 10-D TinyML ensemble, 40-min stress test.", pt_size=8.5, bold_col=GREEN_ACC)
    add_bullet(tf_l, "Phase 2 (Completed)", "Closed-loop priority scheduler, dynamic solar/tariff simulator, overload cutoffs.", pt_size=8.5, bold_col=GREEN_ACC)
    add_bullet(tf_l, "Phase 3 (Next 30 Days)", "4-layer custom DIN-rail PCB with integrated SSRs; 10-home pilot testbed.", pt_size=8.5, bold_col=ORANGE_ACC)

    # Right Column: Feasibility & Empirical Validation Proof
    draw_card(slide, Inches(0.8) + w_col + gap, Inches(1.5), w_col, Inches(5.5), fill_color=CARD_BG, border_color=CARD_BORDER)
    tb_r = slide.shapes.add_textbox(Inches(0.8) + w_col + gap + Inches(0.15), Inches(1.6), w_col - Inches(0.3), Inches(5.3))
    tf_r = tb_r.text_frame
    tf_r.word_wrap = True

    p2 = tf_r.paragraphs[0]
    p2.text = "TECHNICAL FEASIBILITY & EMPIRICAL PROOF (TRL-6)"
    p2.font.name = "Segoe UI"
    p2.font.size = Pt(10.5)
    p2.font.bold = True
    p2.font.color.rgb = ORANGE_ACC
    p2.space_after = Pt(4)

    add_bullet(tf_r, "Validated on 10,209 Physical Samples", "Trained on fused corpus combining 6,010 offline samples with 4,199 samples from a continuous 40-minute, 8-cycle live hardware stress test.", pt_size=8.8)
    add_bullet(tf_r, "85.26% Overall Classification Accuracy", "Corpus fusion boosted bulb precision from 71.97% to 85.67% (+13.70% gain) while slashing false bulb triggers 16-fold from 1.60% down to 0.10%.", pt_size=8.8)
    add_bullet(tf_r, "Deterministic 2.84 ms Inference", "Fully on-device inference; zero cloud round-trip delay; operates 100% autonomously during internet outages.", pt_size=8.8)

    # Multi-panel Dashboard Picture
    dash_path = os.path.join(IMG_DIR, "EdgeWatt_P_image6.png")
    if os.path.isfile(dash_path):
        slide.shapes.add_picture(dash_path, Inches(0.8) + w_col + gap + Inches(0.15), Inches(3.6), width=Inches(5.45), height=Inches(2.4))

    # Metric bar at bottom right
    add_metric_pill(slide, Inches(0.8) + w_col + gap + Inches(0.15), Inches(6.1), Inches(1.7), Inches(0.8), "85.26%", "Ensemble Accuracy", CYAN_ACCENT)
    add_metric_pill(slide, Inches(0.8) + w_col + gap + Inches(2.0), Inches(6.1), Inches(1.7), Inches(0.8), "0.10%", "False Triggers (16x drop)", GREEN_ACC)
    add_metric_pill(slide, Inches(0.8) + w_col + gap + Inches(3.85), Inches(6.1), Inches(1.7), Inches(0.8), "10,209", "Benchmarked Samples", ORANGE_ACC)

def build_slide_8(prs):
    # =========================================================
    # SLIDE 8: 08 | References
    # =========================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_DARK)
    add_header(slide, "08", "References", "Cite credible sources used to understand the problem and design the solution.  |  SLIDE 8")

    w_card = Inches(5.75)
    h_card = Inches(2.65)
    gap_x = Inches(0.23)
    gap_y = Inches(0.18)

    # Reference 1
    draw_card(slide, Inches(0.8), Inches(1.5), w_card, h_card, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb1 = slide.shapes.add_textbox(Inches(0.95), Inches(1.6), w_card - Inches(0.3), h_card - Inches(0.2))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    p1.text = "REFERENCE 1: FOUNDATIONAL NILM & SIGNATURES"
    p1.font.name = "Segoe UI"
    p1.font.size = Pt(10.5)
    p1.font.bold = True
    p1.font.color.rgb = CYAN_ACCENT
    p1.space_after = Pt(6)

    add_bullet(tf1, "Citation", "G. W. Hart, 'Nonintrusive appliance load monitoring,' Proceedings of the IEEE, vol. 80, no. 12, pp. 1870-1891, Dec. 1992.", pt_size=8.8)
    add_bullet(tf1, "Key Contribution", "Pioneered non-intrusive electrical monitoring; established mathematical foundations for macroscopic load disaggregation from aggregate feeder current.", pt_size=8.8)
    add_bullet(tf1, "Link / DOI", "https://doi.org/10.1109/5.192069", pt_size=8.5, bold_col=TEXT_DIM, text_col=CYAN_ACCENT)

    # Reference 2
    draw_card(slide, Inches(0.8) + w_card + gap_x, Inches(1.5), w_card, h_card, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb2 = slide.shapes.add_textbox(Inches(0.8) + w_card + gap_x + Inches(0.15), Inches(1.6), w_card - Inches(0.3), h_card - Inches(0.2))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    p2.text = "REFERENCE 2: EMBEDDED CURRENT-ONLY TINYML"
    p2.font.name = "Segoe UI"
    p2.font.size = Pt(10.5)
    p2.font.bold = True
    p2.font.color.rgb = ORANGE_ACC
    p2.space_after = Pt(6)

    add_bullet(tf2, "Citation", "M. Tabanelli et al., 'Trimming features for embedded NILM on microcontroller-class smart meters,' IEEE Transactions on Instrumentation and Measurement, vol. 70, pp. 1-10, 2021.", pt_size=8.8)
    add_bullet(tf2, "Key Contribution", "Demonstrated that current-only sensing achieves nearly 80% accuracy on MCU hardware, validating the removal of high-voltage AC reference circuits.", pt_size=8.8)
    add_bullet(tf2, "Link / DOI", "https://doi.org/10.1109/TIM.2021.3115598", pt_size=8.5, bold_col=TEXT_DIM, text_col=ORANGE_ACC)

    # Reference 3
    draw_card(slide, Inches(0.8), Inches(1.5) + h_card + gap_y, w_card, h_card, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb3 = slide.shapes.add_textbox(Inches(0.95), Inches(1.5) + h_card + gap_y + Inches(0.1), w_card - Inches(0.3), h_card - Inches(0.2))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    p3 = tf3.paragraphs[0]
    p3.text = "REFERENCE 3: DEMAND RESPONSE & SMART SCHEDULING"
    p3.font.name = "Segoe UI"
    p3.font.size = Pt(10.5)
    p3.font.bold = True
    p3.font.color.rgb = GREEN_ACC
    p3.space_after = Pt(6)

    add_bullet(tf3, "Citation", "A. Barbato and A. Capone, 'Optimization models and methods for demand-side management in smart grids,' IEEE PES Innovative Smart Grid Technologies (ISGT), 2014.", pt_size=8.8)
    add_bullet(tf3, "Key Contribution", "Formulated optimization models for household peak-shaving, constraint handling under shared power limits, and deadline-guaranteed scheduling.", pt_size=8.8)
    add_bullet(tf3, "Link / DOI", "https://doi.org/10.1109/ISGT.2014.6811498", pt_size=8.5, bold_col=TEXT_DIM, text_col=GREEN_ACC)

    # Reference 4
    draw_card(slide, Inches(0.8) + w_card + gap_x, Inches(1.5) + h_card + gap_y, w_card, h_card, fill_color=CARD_BG, border_color=CARD_BORDER)
    tb4 = slide.shapes.add_textbox(Inches(0.8) + w_card + gap_x + Inches(0.15), Inches(1.5) + h_card + gap_y + Inches(0.1), w_card - Inches(0.3), h_card - Inches(0.2))
    tf4 = tb4.text_frame
    tf4.word_wrap = True
    p4 = tf4.paragraphs[0]
    p4.text = "REFERENCE 4: POLICY FRAMEWORK & OPEN-SOURCE REPO"
    p4.font.name = "Segoe UI"
    p4.font.size = Pt(10.5)
    p4.font.bold = True
    p4.font.color.rgb = CYAN_ACCENT
    p4.space_after = Pt(6)

    add_bullet(tf4, "Government Framework", "Ministry of New and Renewable Energy (MNRE), Govt. of India, 'PM Surya Ghar: Muft Bijli Yojana National Operational Framework,' 2024. https://pmsuryaghar.gov.in", pt_size=8.8)
    add_bullet(tf4, "Project Repository & Codebase", "EdgeWatt-OptiGrid Open-Source Artifacts: Complete C++ FreeRTOS firmware, 10-D feature extractor, trained ensemble models, 10,209-sample empirical validation corpus, and Streamlit dashboard.", pt_size=8.8)
    add_bullet(tf4, "GitHub Repository", "https://github.com/dhineshkarthick/EdgeWatt-NILM", pt_size=8.5, bold_col=TEXT_DIM, text_col=CYAN_ACCENT)

def main():
    print("[*] Creating 16:9 presentation matching CMR HACKFEST 4.0 template...")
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

    print("[*] Building Slide 5: 04 | Proposed Solution (with Architecture Diagram)...")
    build_slide_5(prs)

    print("[*] Building Slide 6: 05 | Technical Approach (with Prototype & Timeline)...")
    build_slide_6(prs)

    print("[*] Building Slide 7: 07 | Market Potential & Feasibility (with TRL-6 Proof)...")
    build_slide_7(prs)

    print("[*] Building Slide 8: 08 | References...")
    build_slide_8(prs)

    print(f"[*] Saving presentation to: {OUTPUT_PPTX}")
    prs.save(OUTPUT_PPTX)
    print(f"[+] PPTX saved successfully ({os.path.getsize(OUTPUT_PPTX):,} bytes).")

    print("[*] Converting PPTX to PDF via PowerPoint COM automation...")
    try:
        import win32com.client
        import time

        ppt_app = win32com.client.Dispatch("PowerPoint.Application")
        # 17 represents ppSaveAsPDF
        deck = ppt_app.Presentations.Open(os.path.abspath(OUTPUT_PPTX), WithWindow=False)
        deck.SaveAs(os.path.abspath(OUTPUT_PDF), 32)
        deck.Close()
        ppt_app.Quit()
        print(f"[+] PDF converted successfully ({os.path.getsize(OUTPUT_PDF):,} bytes).")
    except Exception as e:
        print("[!] Note on PDF conversion:", e)

if __name__ == "__main__":
    main()

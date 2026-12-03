import os
import math
from PIL import Image, ImageDraw, ImageFont

def draw_hexagon(draw, center, radius, fill, outline=None, width=1):
    x, y = center
    points = []
    for i in range(6):
        angle_deg = 60 * i - 30
        angle_rad = math.radians(angle_deg)
        points.append((x + radius * math.cos(angle_rad), y + radius * math.sin(angle_rad)))
    draw.polygon(points, fill=fill, outline=outline)
    if outline and width > 1:
        for w in range(1, width):
            draw.polygon(points, outline=outline)

def draw_flame(draw, box, outer_fill, inner_fill):
    # box: (x0, y0, x1, y1)
    x0, y0, x1, y1 = box
    cx = (x0 + x1) / 2
    w = x1 - x0
    h = y1 - y0
    # Outer flame (layered teardrop polygon with clear pointed tip curving slightly)
    outer_points = [
        (cx - w * 0.25, y1),
        (cx + w * 0.3, y1),
        (x1 - w * 0.05, y0 + h * 0.4),
        (cx + w * 0.2, y0),  # pointed tip curving slightly right
        (cx, y0 + h * 0.2),
        (x0 + w * 0.1, y0 + h * 0.55),
        (cx - w * 0.25, y1),
    ]
    draw.polygon(outer_points, fill=outer_fill)

    # Inner flame (inner yellow teardrop polygon)
    inner_points = [
        (cx - w * 0.08, y1 - h * 0.1),
        (cx + w * 0.12, y1 - h * 0.1),
        (cx + w * 0.1, y0 + h * 0.45),
        (cx + w * 0.16, y0 + h * 0.25),
        (cx, y0 + h * 0.4),
        (cx - w * 0.02, y0 + h * 0.6),
        (cx - w * 0.08, y1 - h * 0.1),
    ]
    draw.polygon(inner_points, fill=inner_fill)

def generate_entry():
    width, height = 1024, 1024
    img = Image.new("RGB", (width, height), color="#0B132B")
    draw = ImageDraw.Draw(img)

    # Font paths
    font_dir = "/usr/share/fonts/truetype/dejavu/"
    font_sans = os.path.join(font_dir, "DejaVuSans.ttf")
    font_sans_bold = os.path.join(font_dir, "DejaVuSans-Bold.ttf")
    font_mono = os.path.join(font_dir, "DejaVuSansMono.ttf")
    font_mono_bold = os.path.join(font_dir, "DejaVuSansMono-Bold.ttf")

    # Load fonts
    try:
        f_title = ImageFont.truetype(font_sans_bold, 22)
        f_subtitle = ImageFont.truetype(font_sans, 15)
        f_name = ImageFont.truetype(font_sans_bold, 26)
        f_badge_title = ImageFont.truetype(font_sans_bold, 28)
        f_badge_sub = ImageFont.truetype(font_sans, 16)
        f_streak_title = ImageFont.truetype(font_sans_bold, 20)
        f_streak_sub = ImageFont.truetype(font_sans, 15)
        f_wallet_label = ImageFont.truetype(font_sans_bold, 13)
        f_wallet_val = ImageFont.truetype(font_mono_bold, 21)
        f_quote = ImageFont.truetype(font_sans, 15)
        f_quote_large = ImageFont.truetype(font_sans, 21)
        f_avatar = ImageFont.truetype(font_sans_bold, 36)
    except Exception as e:
        print(f"Error loading fonts: {e}")
        f_title = f_subtitle = f_name = f_badge_title = f_badge_sub = f_streak_title = f_streak_sub = f_wallet_label = f_wallet_val = f_quote = f_quote_large = f_avatar = ImageFont.load_default()

    # Colors
    bg_card = "#14213D"
    card_border = "#223354"
    text_primary = "#F8FAFC"
    text_muted = "#94A3B8"
    gold = "#F5B301"
    gold_dark = "#D99B00"
    accent_blue = "#3B82F6"
    flame_orange = "#F97316"
    flame_yellow = "#FBBF24"

    # 1. Top Bar (y: 35 to 85)
    draw.text((44, 45), "AgentQuest", fill=text_primary, font=f_title)
    # Profile pill badge on top right
    pill_box = (860, 42, 980, 74)
    draw.rounded_rectangle(pill_box, radius=16, fill="#1E293B", outline="#334155", width=1)
    draw.text((890, 48), "PROFILE", fill=gold, font=f_subtitle)

    # Divider line under top bar
    draw.line([(40, 95), (984, 95)], fill="#1E293B", width=2)

    # 2. Profile Header (y: 115 to 225)
    # Avatar circle at (100, 170), radius 38
    avatar_center = (100, 170)
    avatar_r = 38
    draw.ellipse([avatar_center[0]-avatar_r, avatar_center[1]-avatar_r, avatar_center[0]+avatar_r, avatar_center[1]+avatar_r], fill="#2563EB")
    # Letter K
    draw.text((88, 150), "K", fill="#FFFFFF", font=f_avatar)

    # Display name & subtitle
    draw.text((156, 142), "lucky-comet-41", fill=text_primary, font=f_name)
    draw.text((156, 178), "Agent ID hunter1159.ai — BNB Chain", fill=text_muted, font=f_subtitle)

    # Online pill indicator
    pill_online_box = (870, 148, 968, 180)
    draw.rounded_rectangle(pill_online_box, radius=14, fill="#0F172A", outline="#10B981", width=1)
    draw.ellipse([886, 160, 896, 170], fill="#10B981")
    draw.text((904, 153), "ONLINE", fill="#10B981", font=f_wallet_label)

    # 3. Central BADGE Card (y: 245 to 550)
    badge_card_box = (40, 245, 984, 550)
    draw.rounded_rectangle(badge_card_box, radius=16, fill=bg_card, outline=card_border, width=1)

    # Badge Graphic (Hexagon centered at 512, 365, radius 65)
    hex_center = (512, 365)
    hex_r = 68
    draw_hexagon(draw, hex_center, hex_r + 6, fill=gold_dark)
    draw_hexagon(draw, hex_center, hex_r, fill=gold)
    
    # Inner star/checkmark inside badge (drawn with polygon)
    star_points = [
        (512, 325), (524, 350), (550, 355), (530, 375),
        (535, 400), (512, 388), (489, 400), (494, 375),
        (474, 355), (500, 350)
    ]
    draw.polygon(star_points, fill="#0B132B")

    # Badge text
    draw.text((512, 455), "AGENTQUEST BADGE", fill=text_primary, font=f_badge_title, anchor="mm")
    draw.text((512, 490), "Badge held — minted free on BNB Chain", fill=gold, font=f_badge_sub, anchor="mm")

    # 4. STREAK Row (y: 570 to 675)
    streak_box = (40, 570, 984, 675)
    draw.rounded_rectangle(streak_box, radius=16, fill=bg_card, outline=card_border, width=1)
    
    # Flame glyph
    draw_flame(draw, (70, 595, 110, 650), outer_fill=flame_orange, inner_fill=flame_yellow)

    draw.text((135, 600), "CHECK-IN STREAK: 1 DAY", fill=text_primary, font=f_streak_title)
    draw.text((135, 632), "Checked in today — 3 December 2026", fill=text_muted, font=f_streak_sub)

    # 5. WALLET Row (y: 695 to 800)
    wallet_box = (40, 695, 984, 800)
    draw.rounded_rectangle(wallet_box, radius=16, fill=bg_card, outline=card_border, width=1)

    draw.text((65, 718), "WALLET ADDRESS", fill=gold, font=f_wallet_label)
    wallet_address = "FBw42qCGHVWXu3i4Ae2xJfCaNFWpoF8XkDJbDfUy5fVj"
    draw.text((65, 748), wallet_address, fill=text_primary, font=f_wallet_val)

    # 6. FIRST CHECK-IN Quote Panel (y: 820 to 984)
    quote_box = (40, 820, 984, 984)
    draw.rounded_rectangle(quote_box, radius=16, fill="#121D33", outline=card_border, width=1)
    
    # Left accent bar
    draw.rounded_rectangle((40, 820, 48, 984), radius=4, fill=gold)

    quote_line_1 = "My first check-in: I minted the free badge, tapped check-in before my"
    quote_line_2 = "morning coffee, and half-expected nothing to happen — then the streak lit up at day one."
    footer_text = "AgentQuest • BNB Chain • 3 December 2026"
    
    draw.text((70, 838), "FIRST CHECK-IN REFLECTION", fill=gold, font=f_wallet_label)
    draw.text((70, 868), quote_line_1, fill=text_primary, font=f_quote_large)
    draw.text((70, 900), quote_line_2, fill=text_primary, font=f_quote_large)
    draw.text((70, 942), footer_text, fill=text_muted, font=f_subtitle)

    # Output directory handling
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, 'entry.png')
    img.save(output_path, "PNG")
    print(f"Successfully generated entry at {output_path}")

if __name__ == '__main__':
    generate_entry()

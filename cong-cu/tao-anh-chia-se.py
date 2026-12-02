from PIL import Image, ImageDraw, ImageFont
import sys
out = sys.argv[1]
W, H = 1200, 630
NAVY = (20, 41, 77); ACC = (242, 165, 22); WHITE = (255, 255, 255); SOFT = (207, 216, 234)
img = Image.new('RGB', (W, H), NAVY)
d = ImageDraw.Draw(img)
# glow circle
glow = Image.new('RGB', (W, H), NAVY)
gd = ImageDraw.Draw(glow)
for r in range(520, 0, -8):
    t = r / 520
    c = tuple(int(NAVY[i] * t + (42, 79, 143)[i] * (1 - t)) for i in range(3))
    gd.ellipse((1050 - r, -80 - r, 1050 + r, -80 + r), fill=c)
img = glow; d = ImageDraw.Draw(img)
F = 'C:/Windows/Fonts/'
def f(name, s): return ImageFont.truetype(F + name, s)
bold, semi, reg = 'segoeuib.ttf', 'seguisb.ttf', 'segoeui.ttf'
try: f(semi, 10)
except Exception: semi = bold
# tag
tag = 'THEO KHUNG NỘI DUNG GIÁO DỤC AI – QĐ 2422'
tf = f(semi, 24)
tw = d.textlength(tag, font=tf)
d.rounded_rectangle((70, 60, 70 + tw + 44, 108), 24, outline=ACC, width=2, fill=(58, 58, 50))
d.text((92, 66), tag, font=tf, fill=(255, 201, 85))
# headline
d.text((70, 140), 'Chuyên đề', font=f(bold, 70), fill=WHITE)
d.text((70, 222), 'Giáo dục Trí tuệ nhân tạo', font=f(bold, 70), fill=ACC)
d.text((70, 312), 'Tài liệu giảng dạy từng lớp, từ lớp 1 đến lớp 12', font=f(reg, 34), fill=SOFT)
# pills
x = 70
for label, col in [('Tiểu học · Lớp 1–5', (30, 158, 106)), ('THCS · Lớp 6–9', (37, 99, 201)), ('THPT · Lớp 10–12', (122, 63, 196))]:
    pf = f(semi, 28); w = d.textlength(label, font=pf)
    d.rounded_rectangle((x, 392, x + w + 48, 448), 28, fill=col)
    d.text((x + 24, 399), label, font=pf, fill=WHITE)
    x += w + 48 + 16
# CTA
cta = 'Tải miễn phí  →'
cf = f(bold, 32); cw = d.textlength(cta, font=cf)
d.rounded_rectangle((70, 494, 70 + cw + 64, 560), 33, fill=ACC)
d.text((102, 502), cta, font=cf, fill=(35, 26, 0))
d.text((70 + cw + 100, 510), 'KHBD · Hoạt động học · Đánh giá năng lực AI', font=f(reg, 26), fill=SOFT)
img.save(out, optimize=True)
print('ok')

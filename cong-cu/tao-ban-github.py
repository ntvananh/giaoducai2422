"""Tạo docs/index.html (bản GitHub Pages) từ Index.html (bản Apps Script)."""
import sys, io
src, dst = sys.argv[1], sys.argv[2]
API = 'https://script.google.com/macros/s/AKfycbxPHMoVyuM-IjBIEemvjn1bx_vRfse4mBNivNN7tpJSnqEHOaXYV5L3yp2dhXORouB6nA/exec'
SITE = 'https://ntvananh.github.io/giaoducai2422/'
NHOM = 'https://www.facebook.com/groups/1494316838730596'
h = io.open(src, encoding='utf-8').read()

def rep(old, new):
    global h
    assert h.count(old) == 1, ('not unique/missing', old[:60], h.count(old))
    h = h.replace(old, new)

desc = 'Bộ tài liệu soạn sẵn giúp thầy cô triển khai chuyên đề giáo dục Trí tuệ nhân tạo từ lớp 1 đến lớp 12: kế hoạch bài dạy, hoạt động học và gợi ý đánh giá năng lực AI cho học sinh.'
og = f'''<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}">
<meta property="og:title" content="Chuyên đề giáo dục AI theo khung nội dung 2422 – Tài liệu từng lớp 1–12">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}anh-chia-se.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="vi_VN">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><rect width=%22100%22 height=%22100%22 rx=%2220%22 fill=%22%23f2a516%22/><text x=%2250%22 y=%2268%22 font-size=%2252%22 font-weight=%22800%22 text-anchor=%22middle%22 fill=%22%2314294d%22 font-family=%22Arial%22>AI</text></svg>">
'''
rep('<base target="_top">\n', '')
rep('<link rel="preconnect"', og + '<link rel="preconnect"')
rep("  var isLive = typeof google !== 'undefined' && google.script && google.script.run;",
    f"  var API = '{API}';")
rep("    if(isLive) google.script.run.withSuccessHandler(ok).withFailureHandler(fail).dangKy(d);\n"
    "    else setTimeout(function(){ ok({link:'https://drive.google.com/'}); }, 600); // chế độ xem thử",
    "    fetch(API,{method:'POST',body:JSON.stringify(d)})\n"
    "      .then(function(r){return r.json()})\n"
    "      .then(function(res){ res.ok ? ok(res) : fail({message:res.error}); })\n"
    "      .catch(function(){ fail({message:'Không kết nối được, kiểm tra mạng.'}); });")
rep("  if(isLive) google.script.run.withSuccessHandler(applyCfg).layCauHinh();\n"
    "  else applyCfg({linkNhom:'https://www.facebook.com/groups/1494316838730596', qr:''});",
    f"  applyCfg({{linkNhom:'{NHOM}', qr:''}});")
io.open(dst, 'w', encoding='utf-8', newline='\n').write(h)
print('ok', len(h))

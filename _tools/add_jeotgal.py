# 젓갈 3종 이미지 준비: 썸네일 480x480 정사각 크롭, 상세는 위쪽 '무통장 입금' 안내(식스샵용)를 잘라 낸다
import sys
from PIL import Image
T = 'C:/Users/PC/.claude/projects/C--Users-PC-Contacts/1b6a209a-70b6-4062-909e-9a3cb64d0625/tool-results/'
OUT = 'C:/Users/PC/Contacts/addon_landing/img/'
SRC = {
    'ojingeo': ('mcp-df04b8e5-f46b-475a-bd4e-7cd94a73a8e3-blob-1797209178020-kpd54l.jpg', 'mcp-df04b8e5-f46b-475a-bd4e-7cd94a73a8e3-blob-1797209178576-596d8k.jpg'),
    'ssiat':   ('mcp-df04b8e5-f46b-475a-bd4e-7cd94a73a8e3-blob-1797209178276-s7wxkp.jpg', 'mcp-df04b8e5-f46b-475a-bd4e-7cd94a73a8e3-blob-1797209178463-ka8gua.jpg'),
    'nakji':   ('mcp-df04b8e5-f46b-475a-bd4e-7cd94a73a8e3-blob-1797209177989-u1lphs.jpg', 'mcp-df04b8e5-f46b-475a-bd4e-7cd94a73a8e3-blob-1797209178488-j8yp28.jpg'),
}
for key, (th, de) in SRC.items():
    t = Image.open(T + th).convert('RGB'); w, h = t.size
    s = min(w, h * 0.60)  # 아래 글씨(제품명, 높이 80% 아래) 빼고 그릇 중심(높이 47%)으로
    top = max(0, int(h * 0.47 - s / 2)); left = int((w - s) / 2)
    t.crop((left, top, left + int(s), top + int(s))).resize((480, 480), Image.LANCZOS).save(OUT + key + '.jpg', quality=85)
    d = Image.open(T + de).convert('RGB'); g = d.convert('L')
    y = next(y for y in range(40, 800) if sum(g.getpixel((x, y)) for x in range(0, d.width, 20)) / len(range(0, d.width, 20)) < 50)
    d.crop((0, y, d.width, d.height)).save(OUT + key + '_detail.jpg', quality=82)
    print(key, 'cut', y)

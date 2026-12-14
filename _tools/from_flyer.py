# 안내문(A4 v12) PDF 안의 로고·상품 사진을 꺼낸다 (안내문과 같은 사진을 페이지에도 쓰려고)
import sys
from pypdf import PdfReader
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
for i in PdfReader(src).pages[0].images:
    i.image.save(f'{out}/{i.name}')
    print(i.name, i.image.size, i.image.mode)

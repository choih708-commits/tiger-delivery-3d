# index.html 의 그림 경로를 파일 안에 넣어, 더블클릭만으로 열리는 단독 실행 HTML을 만듭니다.
# 실행: py build_standalone.py
import base64, pathlib, re

here = pathlib.Path(__file__).parent
html = (here / 'index.html').read_text(encoding='utf-8')

def inline(m):
    data = base64.b64encode((here / m.group(1)).read_bytes()).decode()
    return "'data:image/webp;base64," + data + "'"

out = re.sub(r"'(assets/[\w./-]+\.webp)'", inline, html)
target = here / '호랑이택배_3D_단독실행.html'
target.write_text(out, encoding='utf-8')
print('만들었어요:', target.name, f'({target.stat().st_size / 1024 / 1024:.1f} MB)')

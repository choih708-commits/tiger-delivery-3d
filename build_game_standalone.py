# 호랑이택배_배달게임.html 의 그림을 파일 안에 넣어, 더블클릭만으로 열리는 단독 실행 HTML을 만듭니다.
# 실행: py build_game_standalone.py
import base64, json, pathlib
here = pathlib.Path(__file__).parent
html = (here / '호랑이택배_배달게임.html').read_text(encoding='utf-8')
files = ['assets/game_sky.webp', 'assets/game_tiger.webp', 'assets/game_tiger_ride.webp', 'assets/game_tiger_head.webp']
files += sorted('assets/props/' + p.name for p in (here / 'assets/props').glob('*.webp'))
files += ['assets/clouds/c1.webp', 'assets/clouds/c3.webp', 'assets/clouds/c4.webp']
amap = {f: 'data:image/webp;base64,' + base64.b64encode((here / f).read_bytes()).decode() for f in files}
tag = 'three.min.js"></script>'
assert html.count(tag) == 1
inject = tag + '\n<script>(function(){var A=' + json.dumps(amap) + ';THREE.DefaultLoadingManager.setURLModifier(function(u){return A[u]||u;});})();</script>'
out = html.replace(tag, inject)
target = here / '호랑이택배_배달게임_단독실행.html'
target.write_text(out, encoding='utf-8')
print('만들었어요:', target.name, f'({target.stat().st_size / 1024 / 1024:.1f} MB)')

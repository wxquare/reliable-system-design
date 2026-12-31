from pathlib import Path
import re,sys,html
from urllib.parse import unquote
root=Path(__file__).resolve().parents[1]/'book'
errors=[]
if not (root/'index.html').exists():raise SystemExit('Run mdbook build first')
for p in [root/'index.html',*root.glob('0*/*.html'),*root.glob('appendix/*.html')]:
 for raw in re.findall(r'href="([^"]+)"',p.read_text()):
  u=html.unescape(raw)
  if re.match(r'\w+:|/',u):continue
  path,_,anchor=u.partition('#')
  q=(p.parent/path).resolve() if path else p.resolve()
  if not q.exists():errors.append(f'{p}: missing {u}')
  elif anchor and q.suffix=='.html' and unquote(anchor) not in set(re.findall(r'\bid="([^"]+)"',q.read_text())):errors.append(f'{p}: missing fragment {u}')
for e in errors:print(e)
print(f'Built HTML links: {len(errors)} errors')
sys.exit(bool(errors))

from pathlib import Path
import re
path = Path(r'c:\Users\Store\OneDrive\Escritorio\SARIIS\templates\paginas\mis_reportes.html')
text = path.read_text(encoding='utf-8')
match = re.search(r'<script>(.*?)</script>', text, re.S)
if not match:
    raise SystemExit('No script block found')
js = match.group(1)
Path(r'c:\Users\Store\OneDrive\Escritorio\SARIIS\debug_check.js').write_text(js, encoding='utf-8')
print('wrote debug_check.js')

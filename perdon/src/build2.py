import json, os, sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from lib2 import FONTS2, CSS2
from posters2 import P
root=os.path.join(D,'..','canvas'); proto=os.path.join(D,'..','preview'); os.makedirs(proto,exist_ok=True)
for k,(title,w,h,body) in P.items():
    open(f'{proto}/{k}.html','w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8">{FONTS2}<style>{CSS2}</style></head><body>{body}</body></html>')
    props=json.dumps({"$preview":{"width":w,"height":h}})
    open(f'{root}/{k}.dc.html','w').write(f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS2}
<style>
{CSS2}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
''')
    print(k,w,h)

import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import FONTS, CSS
from posters import P
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','canvas'); os.makedirs(root,exist_ok=True)
proto=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','preview'); os.makedirs(proto,exist_ok=True)
for k,(title,w,h,body) in P.items():
    open(f'{proto}/{k}.html','w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{body}</body></html>')
    props=json.dumps({"$preview":{"width":w,"height":h}})
    dc=f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
{CSS}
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
'''
    open(f'{root}/{k}.dc.html','w').write(dc)
    print(k, w, h, len(dc))

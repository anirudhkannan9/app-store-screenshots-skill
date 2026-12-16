#!/usr/bin/env python3
"""Render each top-level <section class="frame"> in an HTML file to out/NN-id.png (1242×2688)
via a Chrome started with --remote-debugging-port=9222. Output goes to out/ next to the HTML file.
Usage: python3 render.py [path/to/frames.html] [frame ids...]   e.g. render.py my-app/frames.html f1 f3
(HTML defaults to ./frames.html; frame ids default to all)
Needs: pip3 install websocket-client; ffmpeg on PATH (for the review sheets)."""
import base64, html as htmllib, json, os, re, shutil, subprocess, sys, time, urllib.parse, urllib.request
from pathlib import Path
try:
    import websocket
except ImportError:
    sys.exit('missing dependency: pip3 install websocket-client')

W, H = 1242, 2688
CDP = 'http://localhost:9222'

args = sys.argv[1:]
src = args.pop(0) if args and (args[0].lower().endswith(('.html', '.htm')) or os.path.isfile(args[0])) else 'frames.html'
src = os.path.abspath(src)
if not os.path.isfile(src): sys.exit(f'not found: {src}')
want = args
HERE = os.path.dirname(src)
OUT = os.path.join(HERE, 'out')

try:
    tab = json.load(urllib.request.urlopen(urllib.request.Request(f'{CDP}/json/new?' + urllib.parse.quote('about:blank', safe=''), method='PUT')))
except OSError:
    sys.exit('no Chrome on :9222. Start one with --remote-debugging-port=9222 (see references/rendering.md)')
ws = websocket.create_connection(tab['webSocketDebuggerUrl'], suppress_origin=True)
_id = 0
def call(method, **params):
    global _id; _id += 1
    ws.send(json.dumps({'id': _id, 'method': method, 'params': params}))
    while True:
        r = json.loads(ws.recv())
        if r.get('id') == _id:
            if 'error' in r: raise RuntimeError(r['error'])
            return r.get('result', {})
def ev(expr):
    return call('Runtime.evaluate', expression=expr, returnByValue=True, awaitPromise=True)['result'].get('value')
def shot(path, w, h, scale=1):
    data = call('Page.captureScreenshot', format='png', clip={'x': 0, 'y': 0, 'width': w, 'height': h, 'scale': scale})['data']
    open(path, 'wb').write(base64.b64decode(data))

WAIT_ASSETS = "Promise.all([document.fonts.ready,...[...document.images].map(i=>i.complete?1:new Promise(r=>{i.onload=i.onerror=r}))]).then(()=>true)"
def load(path):
    uri = Path(path).as_uri()
    call('Page.navigate', url=uri)
    for _ in range(100):  # up to ~10s for the new document to finish loading
        time.sleep(0.1)
        if ev(f"location.href.split('?')[0]==={json.dumps(uri)} && document.readyState==='complete'"): break
    else:
        sys.exit(f'page did not finish loading: {path}')
    ev(WAIT_ASSETS)

def close():
    try: urllib.request.urlopen(f"{CDP}/json/close/{tab['id']}")
    except OSError: pass

try:
    call('Page.enable')
    call('Emulation.setDeviceMetricsOverride', width=W, height=H, deviceScaleFactor=1, mobile=False)
    load(src)
    # top-level frames only (a .frame nested inside a frame, e.g. a phone, is not a screenshot)
    ids = ev("(window.__frames=[...document.querySelectorAll('.frame')].filter(f=>!f.parentElement.closest('.frame'))).map(f=>f.id)")
    if not ids: sys.exit(f'no <section class="frame"> elements found in {src}')
    names = [re.sub(r'[^\w-]', '_', fid) or f'f{i}' for i, fid in enumerate(ids, 1)]
    missing = [w for w in want if w not in ids]
    if missing: print('warning: no frame with id', ', '.join(missing))

    # capture mode: each frame is moved to be a direct child of <body>, everything else hidden,
    # so the preview layout (grids, zoom, transforms, headings) can't shift or scale the capture
    ev("""(()=>{const s=document.createElement('style');s.textContent=
      'html,body{margin:0!important;padding:0!important;zoom:1!important;overflow:hidden!important}'+
      'body>*:not(.__solo){display:none!important}'+
      '.__solo{display:block!important;position:relative!important;margin:0!important;transform:none!important;zoom:1!important;left:0!important;top:0!important}';
      document.head.appendChild(s);return true})()""")
    os.makedirs(OUT, exist_ok=True)
    outs = [os.path.join(OUT, f'{i:02d}-{n}.png') for i, n in enumerate(names, 1)]
    for i, (fid, out) in enumerate(zip(ids, outs)):
        if want and fid not in want: continue
        ev(f"(()=>{{document.querySelectorAll('.__solo').forEach(e=>e.classList.remove('__solo'));const f=window.__frames[{i}];document.body.appendChild(f);f.classList.add('__solo');scrollTo(0,0);return true}})()")
        ev("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true))))")
        shot(out, W, H)
        print('wrote', os.path.relpath(out, HERE), W, 'x', H)

    # review sheets and showcase only make sense for a complete, fresh set
    if want:
        print('partial render: skipped _strip/_thumbs/_showcase (run without ids to rebuild them)')
        sys.exit(0)

    # ---- review sheets: full strip + App Store thumbnail size (3 frames ≈ 1170px total on a phone screen → ~124px each here) ----
    if not shutil.which('ffmpeg'):
        print('ffmpeg not found: skipping _strip.png / _thumbs.png (brew install ffmpeg)')
    else:
        inputs = sum([['-i', o] for o in outs], [])
        n = len(outs)
        stack = f'{"".join(f"[{k}]" for k in range(n))}hstack={n},' if n > 1 else ''  # hstack needs 2+ inputs
        ok = True
        for vf, name in [('scale=2800:-1', '_strip.png'), ('scale=900:-1,pad=iw+40:ih+40:20:20:color=white', '_thumbs.png')]:
            r = subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', *inputs, '-filter_complex', stack + vf, os.path.join(OUT, name)])
            ok &= r.returncode == 0
        print('wrote out/_strip.png, out/_thumbs.png (thumbs ≈ store size)' if ok else 'ffmpeg failed building the review sheets (see error above)')

    # ---- showcase: rounded iPhone frames on a light ground (how the studio and the store present them) ----
    sc = os.path.join(OUT, '_showcase.html')
    imgs = ''.join(f'<img src="{htmllib.escape(urllib.parse.quote(os.path.basename(o)))}">' for o in outs)
    open(sc, 'w').write(f"""<!doctype html><meta charset=utf-8><style>
    body{{margin:0;background:#EDEDEA}} .row{{display:flex;gap:64px;padding:140px 120px;width:max-content}}
    img{{width:{W}px;height:{H}px;object-fit:cover;border-radius:140px;display:block;box-shadow:0 40px 90px rgba(0,0,0,.14)}}</style>
    <div class=row>{imgs}</div>""")
    load(sc)
    w, h = len(outs) * W + (len(outs) - 1) * 64 + 240, H + 280
    call('Emulation.setDeviceMetricsOverride', width=w, height=h, deviceScaleFactor=1, mobile=False)
    ev("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true))))")
    shot(os.path.join(OUT, '_showcase.png'), w, h, 0.5)
    # single rounded frames too
    call('Emulation.setDeviceMetricsOverride', width=W + 240, height=H + 280, deviceScaleFactor=1, mobile=False)
    for i in range(len(outs)):
        ev(f"[...document.images].forEach((im,k)=>im.style.display=k=={i}?'block':'none');new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true))))")
        shot(os.path.join(OUT, f'rounded-{i + 1:02d}.png'), W + 240, H + 280)
    print('wrote out/_showcase.png + out/rounded-NN.png')
finally:
    close()

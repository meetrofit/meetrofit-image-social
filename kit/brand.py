"""Meetrofit brand kit: helper untuk membuat postingan Instagram 1080x1350 (feed) dan 1080x1920 (story).
Semua aset ada di kit/assets. Render: python3 -c "from kit.brand import *" lalu panggil render_post().
"""
import os
KIT=os.path.dirname(os.path.abspath(__file__))
def F(p): return 'file://'+os.path.join(KIT,'assets',p)
LOGO=F('logo.png'); DJKI=F('djki.png')
T={'ov':F('app/ov.jpg'),'pos':F('app/pos.jpg'),'ci':F('app/ci.jpg')}
P={'oh':F('app/oh.jpg'),'oa':F('app/oa.jpg'),'main':F('app/main.jpg'),
   'member_home':F('app/member_home.jpg'),'member_jadwal':F('app/member_jadwal.jpg'),'member_paket':F('app/member_paket.jpg'),'member_harga':F('app/member_harga.jpg'),'member_profil':F('app/member_profil.jpg')}
PRODUK={k:F('produk/'+v) for k,v in {'turnstile':'turnstile.png','swing_gate':'swing_gate.jpg','double_swing':'double_swing.jpg','faceid_pintu':'faceid_pintu.png','body_analyzer':'body_analyzer.png'}.items()}
KLIEN=[(F('klien/'+f),n) for f,n in [('athletic.jpg','Athletic Fitness'),('central.jpg','Central Gym'),('onegym.jpg','One Gym'),('robust.jpg','Robust Fitness'),('shine.jpg','Shine Gym'),('thor.jpg','Thor Gym'),('bigger.jpg','Team Bigger'),('victory.jpg','Victory Gym'),('oshien.jpg','Oshien Fitness'),('pabrikotot.jpg','Pabrik Otot'),('luxury.jpg','Luxury Fitness'),('fitnest.jpg','Fitnest+'),('ans.jpg','ANS')]]
RED='#E11D2E'; RED2='#A50E1C'; INK='#121216'; MUT='#5C5C68'; WA='0815-1515-1622'
def ic(d,sz=28,sw=2.3): return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'
IC={'member':'M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 3a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75',
'pos':'M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4zM3 6h18M16 10a4 4 0 0 1-8 0','scan':'M3 7V3h4M17 3h4v4M21 17v4h-4M7 21H3v-4M7 12h10',
'cal':'M3 5h18v16H3zM16 3v4M8 3v4M3 10h18','staff':'M12 3a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM4 21v-1a7 7 0 0 1 14 0v1','chart':'M3 3v18h18M7 15l4-4 3 3 6-6',
'x':'M18 6 6 18M6 6l12 12','check':'M20 6 9 17l-5-5','wa':'M21 11.5a8.4 8.4 0 0 1-12.4 7.4L3 21l2.1-5.6A8.4 8.4 0 1 1 21 11.5z','arrow':'M5 12h14M13 6l6 6-6 6',
'phone':'M7 2h10v20H7zM11 18h2','branch':'M6 3v12M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM18 9a9 9 0 0 1-9 9','bell':'M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9M10.3 21a1.94 1.94 0 0 0 3.4 0'}
def A(l,t,rest=''): return f'position: absolute; left: {l}px; top: {t}px; {rest}'
def doc(title,bg,body,dark=False):
    return f'''<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&amp;display=swap">
<style>
body{{margin:0}}
</style>
</helmet>
<div style="position: relative; width: 1080px; height: 1350px; overflow: hidden; background: {bg}; font-family: 'Plus Jakarta Sans', system-ui, sans-serif; color: {'#FFFFFF' if dark else INK}">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1350}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
def logo(dark=False): return f'<div style="{A(64,60,"padding: 12px 20px; border-radius: 18px; background: #FFFFFF;"+("" if dark else " box-shadow: 0 0 0 1.5px rgba(18,18,22,0.08)"))}"><img src="{LOGO}" alt="Meetrofit" style="display: block; width: 176px; height: 42px"></div>'
def dots(n,dark=False):
    off='rgba(255,255,255,0.3)' if dark else 'rgba(18,18,22,0.15)'
    d=''.join(f'<span style="width: {36 if i==n else 12}px; height: 12px; border-radius: 6px; background: {RED if i==n else off}"></span>' for i in (1,2,3))
    return f'<div style="{A(870,80,"display: flex; gap: 8px; align-items: center")}">{d}</div>'
def tablet(k,l,t,w,z=1): h=round(w*1257/1800); return f'<div style="{A(l,t,f"z-index: {z}; padding: 12px; border-radius: 34px; background: #121216; box-shadow: 0 40px 70px -34px rgba(18,18,22,0.7)")}"><img src="{T[k]}" alt="Tampilan aplikasi Meetrofit" style="display: block; width: {w}px; height: {h}px; border-radius: 22px"></div>'
def phone(k,l,t,w,z=2,rot=0):
    h=round(w*2.164); return f'<div style="{A(l,t,f"z-index: {z}; padding: 9px; border-radius: 44px; background: #121216; box-shadow: 0 40px 70px -30px rgba(0,0,0,0.75); transform: rotate({rot}deg)")}"><img src="{P[k]}" alt="Aplikasi Meetrofit Owner" style="display: block; width: {w}px; height: {h}px; border-radius: 36px; object-fit: cover; object-position: top"></div>'
def doc(title,bg,body,dark=False,w=1080,h=1350):
    return f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><title>{title}</title><style>body{{margin:0}}</style></head><body>
<div style="position: relative; width: {w}px; height: {h}px; overflow: hidden; background: {bg}; font-family: 'Plus Jakarta Sans','Poppins', system-ui, sans-serif; color: {'#FFFFFF' if dark else INK}">
{body}
</div></body></html>'''
def dots(n,total=4):
    d=''.join(f'<span style="width: {34 if i==n else 12}px; height: 12px; border-radius: 6px; background: {RED if i==n else "rgba(18,18,22,0.15)"}"></span>' for i in range(1,total+1))
    return f'<div style="{A(900,86,"display: flex; gap: 8px; align-items: center")}">{d}</div>'
BG='#FFFFFF'

def kicker(t,y=190): return f'<div style="{A(64,y,f"display: inline-flex; align-items: center; gap: 8px; height: 42px; padding: 0 18px; border-radius: 999px; background: rgba(225,29,46,0.1); color: {RED}; font-size: 20px; font-weight: 800; letter-spacing: 1.4px")}">{t}</div>'
def h1(a,bb,y=254,sz=80): return f'<h1 style="{A(64,y,f"width: 960px; margin: 0; font-size: {sz}px; line-height: 1.02; font-weight: 800; letter-spacing: -3px")}">{a}<br><span style="color: {RED}">{bb}</span></h1>'
def sub(t,y): return f'<p style="{A(64,y,f"width: 900px; margin: 0; font-size: 28px; line-height: 1.42; font-weight: 600; color: {MUT}")}">{t}</p>'
def swipe(): return f'<div style="{A(820,1262,f"display: flex; align-items: center; gap: 10px; font-size: 22px; font-weight: 800; color: {RED}")}">Geser {ic(IC["arrow"],26,2.6)}</div>'

IC.update({'face':'M3 7V5a2 2 0 0 1 2-2h2M17 3h2a2 2 0 0 1 2 2v2M21 17v2a2 2 0 0 1-2 2h-2M7 21H5a2 2 0 0 1-2-2v-2M8 14s1.5 2 4 2 4-2 4-2M9 9h.01M15 9h.01','finger':'M12 10a2 2 0 0 0-2 2c0 1.02-.1 2.51-.26 4M14 13.12c0 2.38 0 6.38-1 8.88M17.29 21.02c.12-.6.43-2.3.5-3.02M2 12a10 10 0 0 1 18-6M2 16h.01M21.8 16c.2-2 .131-5.354 0-6M5 19.5C5.5 18 6 15 6 12a6 6 0 0 1 .34-2M8.65 22c.21-.66.45-1.32.57-2M9 6.8a6 6 0 0 1 9 5.2v2','alert':'M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0zM12 9v4M12 17h.01','lock':'M5 11h14v10H5zM8 11V7a4 4 0 0 1 8 0v4','door':'M13 4h3a2 2 0 0 1 2 2v14M2 20h3M13 20h9M10 12v.01M13 4.6v16.2a1 1 0 0 1-1.2 1L5 20V5.6a2 2 0 0 1 1.5-2l4-1A2 2 0 0 1 13 4.6z','money':'M2 6h20v12H2zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM6 12h.01M18 12h.01','card':'M2 5h20v14H2zM2 10h20'})

def big(t,y,sz=96): return f'<h1 style="{A(64,y,f"width: 952px; margin: 0; font-size: {sz}px; line-height: 1.02; font-weight: 800; letter-spacing: -3.4px")}">{t}</h1>'
R=f'style="color: {RED}"'
def render(slides,outdir,w=1080,h=1350):
    """slides: list of (nama_file, judul, list_html). Menulis outdir/nama_file.jpg"""
    from playwright.sync_api import sync_playwright
    outdir=os.path.abspath(outdir); os.makedirs(outdir,exist_ok=True); out=[]
    with sync_playwright() as pw:
        exe='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b=pw.chromium.launch(executable_path=exe,args=['--allow-file-access-from-files'])
        pg=b.new_page(viewport={'width':w,'height':h})
        for n,t,parts in slides:
            hp=os.path.join(outdir,n+'.html'); open(hp,'w').write(doc(t,BG,'\n'.join(parts),w=w,h=h))
            pg.goto('file://'+hp); pg.wait_for_timeout(500)
            jp=os.path.join(outdir,n+'.jpg'); pg.screenshot(path=jp,type='jpeg',quality=90); out.append(jp)
        b.close()
    return out

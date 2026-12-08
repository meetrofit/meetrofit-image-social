"""Contoh carousel 4 slide (cerita masalah gym -> solusi Face ID/fingerprint). Jalankan dari root repo:
python3 -m kit.examples.cerita_gym  -> hasil di out/cerita_gym/"""
from kit.brand import *
OUT=[]

# 1
b=[logo(),dots(1),kicker(f'{ic(IC["alert"],20,2.6)} CERITA PEMILIK GYM',220)]
b.append(big(f'Paket member<br>sudah habis…',300))
b.append(big(f'<span {R}>tapi kok masih<br>bisa masuk?</span>',520))
b.append(sub('Kejadian ini sering banget terjadi di gym. Tanpa sadar, omzet kamu bocor tiap hari.',790))
b.append(f'<div style="{A(64,960,"width: 952px; height: 210px; box-sizing: border-box; padding: 0 40px; border-radius: 36px; background: #FFF4F4; box-shadow: 0 0 0 2px #F7DCDE; display: flex; align-items: center; gap: 28px")}"><span style="width: 110px; height: 110px; flex-shrink: 0; border-radius: 32px; background: {RED}; color: #FFFFFF; display: flex; align-items: center; justify-content: center">{ic(IC["card"],56,2.2)}</span><span style="display: flex; flex-direction: column; gap: 6px"><b style="font-size: 34px; letter-spacing: -0.6px">Status: <span {R}>EXPIRED</span></b><span style="font-size: 26px; font-weight: 600; color: {MUT}">Belum perpanjang, tapi tetap latihan.</span></span></div>')
b.append(swipe())
OUT.append(('IGMeetrofit1','IG Cerita Gym 1/4 — Masalah',b))
# 2
b=[logo(),dots(2),kicker('PERNAH NGALAMIN INI?'),big('Celahnya ada di<br><span '+R+'>pintu masuk</span>',254,84)]
PR=[('card','Pinjam kartu teman','Satu kartu dipakai bergantian.'),('user' if 'user' in IC else 'staff','Penjaga lagi sibuk','Member lewat tanpa dicek.'),('alert','Lupa bayar, tetap masuk','Paket habis, latihan jalan terus.')]
for i,(k,t,s) in enumerate(PR):
    y=500+i*190
    b.append(f'<div style="{A(64,y,"width: 952px; height: 164px; box-sizing: border-box; padding: 0 36px; border-radius: 32px; background: #FFFFFF; box-shadow: 0 0 0 2px #F1EAE9, 0 22px 40px -30px rgba(18,18,22,0.5); display: flex; align-items: center; gap: 26px")}"><span style="width: 88px; height: 88px; flex-shrink: 0; border-radius: 26px; background: rgba(225,29,46,0.1); color: {RED}; display: flex; align-items: center; justify-content: center">{ic(IC[k],42)}</span><span style="display: flex; flex-direction: column; gap: 6px"><b style="font-size: 36px; letter-spacing: -0.8px">{t}</b><span style="font-size: 25px; font-weight: 600; color: {MUT}">{s}</span></span></div>')
b.append(f'<div style="{A(64,1100,f"width: 952px; display: flex; align-items: center; gap: 18px; font-size: 32px; font-weight: 800; letter-spacing: -0.6px")}"><span style="width: 64px; height: 64px; border-radius: 20px; background: {RED}; color: #FFFFFF; display: flex; align-items: center; justify-content: center">{ic(IC["money"],32)}</span><span>Ujung-ujungnya: <span {R}>omzet bocor.</span></span></div>')
b.append(swipe())
OUT.append(('IGMeetrofit2','IG Cerita Gym 2/4 — Celah',b))
# 3
b=[logo(),dots(3),kicker('SOLUSINYA'),big('Pintu cuma buka<br><span '+R+'>kalau paket aktif</span>',254,84)]
b.append(f'<div style="{A(64,500,"width: 952px; display: flex; gap: 24px")}">'+''.join(f'<div style="flex: 1; height: 200px; box-sizing: border-box; border-radius: 32px; background: #FFFFFF; box-shadow: 0 0 0 2px #F1EAE9; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px"><span style="width: 96px; height: 96px; border-radius: 30px; background: linear-gradient(135deg, {RED}, {RED2}); color: #FFFFFF; display: flex; align-items: center; justify-content: center">{ic(IC[k],50,2.2)}</span><b style="font-size: 32px">{t}</b></div>' for k,t in [('face','Face ID'),('finger','Fingerprint')])+'</div>')
b.append(f'<div style="{A(64,730,f"width: 952px; text-align: center; font-size: 26px; font-weight: 700; color: {MUT}")}">Member scan → sistem cek paket otomatis</div>')
def res(y,ok):
    bg='#ECFDF3' if ok else '#FFF1F2'; c='#15803D' if ok else RED; k='check' if ok else 'x'
    t='Paket aktif' if ok else 'Paket expired'; s='Pintu terbuka, check-in tercatat.' if ok else 'Pintu terkunci. Tidak ada celah.'
    return f'<div style="{A(64,y,f"width: 952px; height: 170px; box-sizing: border-box; padding: 0 36px; border-radius: 32px; background: {bg}; display: flex; align-items: center; gap: 26px")}"><span style="width: 88px; height: 88px; flex-shrink: 0; border-radius: 50%; background: {c}; color: #FFFFFF; display: flex; align-items: center; justify-content: center">{ic(IC[k],44,3)}</span><span style="display: flex; flex-direction: column; gap: 6px"><b style="font-size: 36px; color: {c}; letter-spacing: -0.6px">{t}</b><span style="font-size: 26px; font-weight: 600; color: {INK}">{s}</span></span></div>'
b.append(res(800,True)); b.append(res(994,False))
b.append(swipe())
OUT.append(('IGMeetrofit3','IG Cerita Gym 3/4 — Solusi',b))
# 4 mockup + CTA
b=[logo(),dots(4),kicker('MEETROFIT'),big('Gym aman,<br><span '+R+'>omzet nggak bocor</span>',254,80)]
b.append(f'<div aria-hidden="true" style="{A(-80,600,"width: 1240px; height: 1240px; border-radius: 50%; background: radial-gradient(circle at 40% 25%, #F0343F, #E11D2E 45%, #A50E1C)")}"></div>')
b.append(tablet('ov',64,540,660,2))
b.append(phone('oh',690,520,240,3,4))
b.append(f'<div style="{A(64,1050,f"z-index: 4; width: 952px; height: 210px; box-sizing: border-box; padding: 0 34px; border-radius: 34px; background: #FFFFFF; display: flex; align-items: center; justify-content: space-between; box-shadow: 0 30px 60px -24px rgba(40,0,6,0.6)")}"><span style="display: flex; flex-direction: column; gap: 6px"><span style="font-size: 20px; font-weight: 800; letter-spacing: 1.2px; color: {RED}">COBA GRATIS 30 HARI</span><b style="font-size: 34px; letter-spacing: -0.8px">Support Face ID &amp; Fingerprint</b><span style="font-size: 22px; font-weight: 600; color: {MUT}">Chat kami untuk demo</span></span><span style="display: inline-flex; align-items: center; gap: 12px; height: 80px; padding: 0 26px; border-radius: 24px; background: linear-gradient(135deg, {RED}, {RED2}); color: #FFFFFF; font-size: 28px; font-weight: 800">{ic(IC["wa"],30)}{WA}</span></div>')
OUT.append(('IGMeetrofit4','IG Cerita Gym 4/4 — Solusi Meetrofit',b))

if __name__=='__main__':
    print(render(OUT,'out/cerita_gym'))

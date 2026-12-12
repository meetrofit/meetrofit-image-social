"""Carousel 4 slide + story: tips bisnis gym (retensi member). Jalankan dari root repo:
python3 -m kit.examples.tips_retensi  -> hasil di out/tips_retensi/"""
from kit.brand import *
OUT=[]
CARD="background: #FFFFFF; box-shadow: 0 0 0 2px #F1EAE9, 0 22px 40px -30px rgba(18,18,22,0.5)"

def tip(y,n,t,s,h=190,w=952,x=64,ts=36,ss=25):
    return f'<div style="{A(x,y,f"width: {w}px; height: {h}px; box-sizing: border-box; padding: 0 36px; border-radius: 32px; {CARD}; display: flex; align-items: center; gap: 28px")}"><span style="width: 88px; height: 88px; flex-shrink: 0; border-radius: 26px; background: linear-gradient(135deg, {RED}, {RED2}); color: #FFFFFF; display: flex; align-items: center; justify-content: center; font-size: 44px; font-weight: 800">{n}</span><span style="display: flex; flex-direction: column; gap: 8px"><b style="font-size: {ts}px; letter-spacing: -0.8px">{t}</b><span style="font-size: {ss}px; line-height: 1.35; font-weight: 600; color: {MUT}">{s}</span></span></div>'

TIPS=[('1','Sapa sebelum paketnya habis','Chat member beberapa hari sebelum masa aktifnya berakhir.'),
      ('2','Perhatikan yang mulai jarang datang','Check-in makin jarang biasanya tanda mulai ragu.'),
      ('3','Kasih target baru','Tawarkan kelas atau sesi PT supaya ada alasan balik.')]

# 1
b=[logo(),dots(1),kicker('TIPS BISNIS GYM',220)]
b.append(big(f'Jaga member<br><span {R}>yang sudah ada</span>',310,108))
b.append(sub('Cari member baru itu capek. Member yang rutin perpanjang adalah pemasukan yang datang lagi tiap bulan, tanpa biaya promosi ulang.',600))
b.append(f'<div style="{A(64,820,"width: 952px; height: 210px; box-sizing: border-box; padding: 0 40px; border-radius: 36px; background: #FFF4F4; box-shadow: 0 0 0 2px #F7DCDE; display: flex; align-items: center; gap: 28px")}"><span style="width: 110px; height: 110px; flex-shrink: 0; border-radius: 32px; background: {RED}; color: #FFFFFF; display: flex; align-items: center; justify-content: center">{ic(IC["member"],56,2.2)}</span><span style="display: flex; flex-direction: column; gap: 6px"><b style="font-size: 34px; letter-spacing: -0.6px">3 kebiasaan kecil</b><span style="font-size: 26px; font-weight: 600; color: {MUT}">yang bikin member betah. Geser.</span></span></div>')
b.append(swipe())
OUT.append(('IGMeetrofit1','IG Tips Retensi 1/4',b))

# 2
b=[logo(),dots(2),kicker('3 KEBIASAAN'),big('Biar member<br><span '+R+'>nggak hilang</span>',254,84)]
for i,(n,t,s) in enumerate(TIPS):
    b.append(tip(500+i*215,n,t,s))
b.append(swipe())
OUT.append(('IGMeetrofit2','IG Tips Retensi 2/4',b))

# 3
b=[logo(),dots(3),kicker('KUNCINYA'),big('Semua itu butuh<br><span '+R+'>data yang rapi</span>',254,84)]
def col(x,head,ok,items):
    bg='#FFFFFF' if ok else '#F6F6F8'; c=RED if ok else MUT; k='check' if ok else 'x'
    sh='0 0 0 3px '+RED if ok else '0 0 0 2px #E6E6EA'
    li=''.join(f'<div style="display: flex; align-items: flex-start; gap: 14px; font-size: 26px; line-height: 1.3; font-weight: 700; color: {INK if ok else MUT}"><span style="flex-shrink: 0; width: 40px; height: 40px; border-radius: 50%; background: {c}; color: #FFFFFF; display: flex; align-items: center; justify-content: center">{ic(IC[k],22,3)}</span><span>{t}</span></div>' for t in items)
    return f'<div style="{A(x,500,f"width: 464px; height: 470px; box-sizing: border-box; padding: 40px 34px; border-radius: 34px; background: {bg}; box-shadow: {sh}; display: flex; flex-direction: column; gap: 30px")}"><b style="font-size: 34px; letter-spacing: -0.8px; color: {c}">{head}</b>{li}</div>'
b.append(col(64,'Catatan di buku',False,['Lupa kapan paket member habis','Nggak tahu siapa yang jarang datang','Data PT dan kelas tercecer']))
b.append(col(552,'Pakai sistem',True,['Tanggal berakhir paket kelihatan','Riwayat check-in tiap member tercatat','Transaksi kelas dan PT di satu laporan']))
b.append(f'<div style="{A(64,1030,f"width: 952px; height: 150px; box-sizing: border-box; padding: 0 36px; border-radius: 32px; background: #FFF4F4; display: flex; align-items: center; gap: 24px; font-size: 30px; font-weight: 800; letter-spacing: -0.6px")}"><span style="width: 76px; height: 76px; flex-shrink: 0; border-radius: 24px; background: {RED}; color: #FFFFFF; display: flex; align-items: center; justify-content: center">{ic(IC["bell"],38)}</span><span>Tahu siapa yang perlu disapa, <span {R}>sebelum terlambat.</span></span></div>')
b.append(swipe())
OUT.append(('IGMeetrofit3','IG Tips Retensi 3/4',b))

# 4 mockup + CTA
b=[logo(),dots(4),kicker('MEETROFIT'),big('Data member rapi,<br><span '+R+'>member lebih betah</span>',254,80)]
b.append(f'<div aria-hidden="true" style="{A(-80,600,"width: 1240px; height: 1240px; border-radius: 50%; background: radial-gradient(circle at 40% 25%, #F0343F, #E11D2E 45%, #A50E1C)")}"></div>')
b.append(tablet('ci',64,540,660,2))
b.append(phone('oa',690,520,240,3,4))
b.append(f'<div style="{A(64,1050,f"z-index: 4; width: 952px; height: 210px; box-sizing: border-box; padding: 0 34px; border-radius: 34px; background: #FFFFFF; display: flex; align-items: center; justify-content: space-between; box-shadow: 0 30px 60px -24px rgba(40,0,6,0.6)")}"><span style="display: flex; flex-direction: column; gap: 6px"><span style="font-size: 20px; font-weight: 800; letter-spacing: 1.2px; color: {RED}">COBA GRATIS 30 HARI</span><b style="font-size: 32px; letter-spacing: -0.8px">Member, paket &amp; check-in</b><span style="font-size: 22px; font-weight: 600; color: {MUT}">Chat kami untuk demo</span></span><span style="display: inline-flex; align-items: center; gap: 12px; height: 80px; padding: 0 26px; border-radius: 24px; background: linear-gradient(135deg, {RED}, {RED2}); color: #FFFFFF; font-size: 28px; font-weight: 800">{ic(IC["wa"],30)}{WA}</span></div>')
OUT.append(('IGMeetrofit4','IG Tips Retensi 4/4',b))

# Story 1080x1920
S=[logo(),kicker('TIPS BISNIS GYM',240)]
S.append(big('3 cara bikin<br><span '+R+'>member betah</span>',320,104))
for i,(n,t,s) in enumerate(TIPS):
    S.append(tip(620+i*240,n,t,s,h=210))
S.append(sub('Semuanya jauh lebih gampang kalau data member, paket, dan riwayat check-in sudah tercatat rapi.',1370))
S.append(f'<div style="{A(64,1580,f"width: 952px; height: 220px; box-sizing: border-box; padding: 0 34px; border-radius: 34px; background: linear-gradient(135deg, {RED}, {RED2}); color: #FFFFFF; display: flex; align-items: center; justify-content: space-between")}"><span style="display: flex; flex-direction: column; gap: 8px"><span style="font-size: 22px; font-weight: 800; letter-spacing: 1.2px; opacity: 0.85">COBA GRATIS 30 HARI</span><b style="font-size: 38px; letter-spacing: -0.8px">Meetrofit</b></span><span style="display: inline-flex; align-items: center; gap: 12px; height: 84px; padding: 0 28px; border-radius: 24px; background: #FFFFFF; color: {RED}; font-size: 30px; font-weight: 800">{ic(IC["wa"],32)}{WA}</span></div>')

if __name__=='__main__':
    print(render(OUT,'out/tips_retensi'))
    print(render([('story','IG Story Tips Retensi',S)],'out/tips_retensi',h=1920))

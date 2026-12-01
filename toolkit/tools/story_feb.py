import base64
LOGO=base64.b64encode(open('assets/dongtube_logo.png','rb').read()).decode()
A={21:('② Q♥Q♦','A♠K♠ 46% vs Q♥Q♦ <b>54%</b>','수딧이면 플러시가 생겨<br>3%p 좋아지지만','<b>여전히 페어가 유리</b>'),
22:('폴드','C의 콜 본전 승률 <b>72%</b>','승률 60%로는 <b>부족</b>','빅스택인 나는 51%면 됐지만<br><b>지면 탈락인 C는 신중</b>'),
23:('나','둘 다 K · 7 투페어','5번째 카드 <b>A vs Q</b>','투페어도 <b>5장 승부</b><br>키커가 승패를 가른다'),
24:('콜','하프 팟 → 필요 승률 <b>25%</b>','올인이라 2장 다 본다<br>→ 승률 <b>약 35%</b>','35% &gt; 25%<br><b>콜이 이득</b>'),
25:('폴드','지면 바로 탈락<br>콜 본전 승률 <b>96%</b>','QQ 승률 80%로도 <b>한참 부족</b>','지금 시드 확률 95.4%<br><b>이겨도 +4%p뿐</b>'),
26:('① 약 4%','0.85를 20번 곱하면','= <b>약 3.9%</b>','약 26명 중 1명은 겪는 일<br><b>뱅크롤은 넉넉하게</b>')}
LBL={21:'홀덤 꿀팁 #14',22:'콜? 폴드? #04',23:'이 핸드 몇 등? #02',24:'홀덤 꿀팁 #15',25:'ICM Now로 풀어드림 #02',26:'홀덤 꿀팁 #16'}
for n,(ans,l1,l2,l3) in A.items():
    open(f'story/ans{n:02d}.html','w').write(f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}body{{width:1080px;height:1920px;font-family:'Noto Sans CJK KR';background:radial-gradient(ellipse at 50% 42%,#17905F 0%,#0F6B4A 55%,#0A4F36 100%);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:46px;padding:0 70px;position:relative}}
body::before{{content:"";position:absolute;inset:30px;border:4px solid rgba(241,234,223,.16);border-radius:48px}}
.t{{color:#E3A934;font-size:52px;font-weight:900;letter-spacing:6px}}.q{{background:#F1EADF;color:#D33B3B;font-size:70px;font-weight:900;padding:8px 28px}}
.a{{font-size:190px;font-weight:900;color:#F1EADF;letter-spacing:-6px;line-height:1.05;text-align:center;text-shadow:0 10px 0 rgba(0,0,0,.2)}}
.c{{width:100%;background:#F1EADF;border-radius:36px;padding:50px;text-align:center;color:#1B2027;box-shadow:0 16px 0 rgba(0,0,0,.2)}}
.c p{{font-size:52px;font-weight:700;line-height:1.5;padding:22px 0;border-top:4px solid #DDD2C0}}.c p:first-child{{border-top:0;padding-top:0}}.c b{{color:#D33B3B}}
.n{{color:#F1EADF;font-size:44px;font-weight:700;opacity:.9}}img{{position:absolute;bottom:80px;width:190px}}</style></head><body>
<div class="t">{LBL[n]}</div><div class="q">어제 퀴즈 정답</div><div class="a" style="font-size:{190 if len(ans)<=6 else 150}px;white-space:nowrap">{ans}</div>
<div class="c"><p>{l1}</p><p>{l2}</p><p>{l3}</p></div><div class="n">📌 자세한 내용은 게시물에서</div>
<img src="data:image/png;base64,{LOGO}"></body></html>''')

import base64
LOGO=base64.b64encode(open('assets/dongtube_logo.png','rb').read()).decode()
A={27:('① 컷오프','버튼 오른쪽 1칸 = <b>CO</b>','그 오른쪽이 HJ, 그다음 LJ','CO · BTN = <b>레이트 포지션</b><br>가장 넓게 레이즈하는 자리'),
28:('폴드','상금이 고르면 본전 <b>69%</b>','승률 65%로는 <b>부족</b>','이겨도 +4.8만, 지면 −10.8만<br><b>1등이 작으면 지킬 게 크다</b>'),
29:('스플릿','보드만으로 <b>A-K-Q-J-10 스트레이트</b>','둘 다 보드 5장이 최고의 패','키커는 <b>5장 안에 들어갈 때만</b><br>승패를 가른다'),
30:('① 3바퀴','한 바퀴 = 2,000 + 4,000 + <b>4,000</b>','30,000 ÷ 10,000 = <b>3바퀴</b>','앤티가 없으면 5바퀴<br><b>앤티 대회는 더 빨리 급해진다</b>'),
31:('콜','B 올인 콜 본전 <b>53%</b>','A4 약 57% &gt; 53%<br><b>콜이 이득</b>','이기면 내가 30,000칩 2위<br><b>칩리더와 붙을 때보다 얻는 게 크다</b>'),
32:('① A♠ 플러시','스페이드 3장 → <b>플러시</b> 가능','플러시 중 최고는 <b>A♠ 포함</b>','보드에 페어가 없어 풀하우스 불가<br><b>A♠ + 스페이드가 너트</b>')}
LBL={27:'홀덤 꿀팁 #17',28:'콜? 폴드? #05',29:'이 핸드 몇 등? #03',30:'홀덤 꿀팁 #18',31:'ICM Now로 풀어드림 #03',32:'홀덤 꿀팁 #19'}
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

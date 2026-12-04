# REFERENCE spec of a shipped 75 s Short about burn first-aid myths (exec'd by templates/layered_build/gen.py).
# Images are not included: read it for structure (25 sets, 36 layers, rigs, overlays, per-scene cameras, titles).
# Frame coords 1080x1920. Video time = Deepgram word start + 0.1 s.
DUR = 75.0
DAMP = 0.6
NODAMP = {'tea', 'stove', 'why', 'heat', 'tap'}
SHT = dict(cast=0.22, len=0.3, skew=-40, blur=8, contact=0.55, cw=0.85, ch=40)       # objects resting on a table/floor
SHS = dict(cast=0.0, contact=0.4, cw=0.7, ch=30)                                     # soft contact only
def L(id, img, x, y, w=None, h=None, **kw):
    d = dict(id=id, img=img, x=x, y=y); d.update(kw)
    if w: d['w'] = w
    if h: d['h'] = h
    return d

# ---------------- liquid / glow overlays (scene space, move with the scene camera) ----------------
TEA_OV = '''<svg class="ov" viewBox="0 0 1080 1920">
  <g id="teaRib" opacity="0">
    <path id="teaG" d="M0 0" fill="none" stroke="rgba(150,90,40,.45)" stroke-width="96" stroke-linecap="round" stroke-dasharray="2000" stroke-dashoffset="2000" style="filter:blur(8px)"/>
    <path id="teaP" d="M0 0" fill="none" stroke="url(#gTea)" stroke-width="66" stroke-linecap="round" stroke-dasharray="2000" stroke-dashoffset="2000"/>
    <path id="teaH" d="M0 0" fill="none" stroke="rgba(255,240,210,.85)" stroke-width="12" stroke-linecap="round" stroke-dasharray="60 90" stroke-dashoffset="0"/>
    <path id="teaH2" d="M0 0" fill="none" stroke="rgba(255,225,180,.6)" stroke-width="7" stroke-linecap="round" stroke-dasharray="30 120" stroke-dashoffset="0"/>
  </g>
  <g id="splash" opacity="0" fill="#c98d52" stroke="rgba(255,240,210,.7)" stroke-width="3">
    <circle id="sp1" cx="170" cy="1250" r="20"/><circle id="sp2" cx="170" cy="1250" r="16"/><circle id="sp3" cx="170" cy="1250" r="22"/>
    <circle id="sp4" cx="170" cy="1250" r="13"/><circle id="sp5" cx="170" cy="1250" r="18"/><circle id="sp6" cx="170" cy="1250" r="11"/>
    <ellipse id="spPool" cx="170" cy="1262" rx="10" ry="6" fill="#b87a45" stroke="none"/>
  </g>
</svg>'''
STEAMF = lambda p: ''.join(f'<div class="glow" id="{p}{i}" style="left:-110px;top:-110px;width:220px;height:220px;background:radial-gradient(closest-side, rgba(255,255,255,.75), rgba(255,255,255,.25) 55%, rgba(255,255,255,0))"></div>' for i in range(1, 6))
STEAM = STEAMF('st')
STEAM2 = ''.join(f'<div class="glow" id="{i}" style="left:-140px;top:-140px;width:280px;height:280px;background:radial-gradient(closest-side, rgba(255,255,255,.8), rgba(255,255,255,.3) 55%, rgba(255,255,255,0))"></div>' for i in ('sm1', 'sm2', 'sm3', 'sm4', 'sm5', 'sm6'))
PASTE_LINE = '''<svg class="ov" viewBox="0 0 1080 1920"><g style="filter:drop-shadow(0 6px 5px rgba(60,30,10,.35))">
  <path id="pasteL" d="M462 1160 C 440 1168, 412 1172, 388 1170 S 362 1166, 346 1172" fill="none" stroke="#f7fbff" stroke-width="30" stroke-linecap="round" stroke-dasharray="240" stroke-dashoffset="240" opacity="0"/>
  <path id="pasteL2" d="M462 1160 C 440 1168, 412 1172, 388 1170 S 362 1166, 346 1172" fill="none" stroke="#5bb6ff" stroke-width="6" stroke-linecap="round" stroke-dasharray="240" stroke-dashoffset="240" opacity="0" transform="translate(0,-4)"/></g></svg>'''
# skin model (front view, skin_a): top face y 520-860 around x 540, front face beige 860-900, pink 900-1320, fat 1320-1640
HEAT_A = '''<div class="glow" id="heatA" style="left:290px;top:560px;width:420px;height:300px;mix-blend-mode:screen;background:radial-gradient(closest-side, rgba(255,235,160,.95), rgba(255,140,30,.75) 45%, rgba(255,60,10,0))"></div>
<div class="glow" id="heatD" style="left:330px;top:740px;width:420px;height:420px;mix-blend-mode:screen;background:radial-gradient(closest-side, rgba(255,230,150,.95), rgba(255,120,30,.7) 45%, rgba(255,50,10,0))"></div>
<svg class="ov" viewBox="0 0 1080 1920" style="mix-blend-mode:normal">
  <g id="lidA" opacity="0" style="filter:drop-shadow(0 10px 8px rgba(0,0,0,.35))">
    <path d="M250 640 C 300 560, 760 560, 820 640 C 840 700, 820 760, 760 790 C 600 840, 420 830, 300 790 C 240 760, 225 700, 250 640 Z" fill="#f4f8fc"/>
    <path d="M300 640 C 380 590, 640 590, 740 630" fill="none" stroke="#ffffff" stroke-width="16" stroke-linecap="round" opacity=".9"/>
    <path d="M330 700 C 450 720, 640 720, 760 690" fill="none" stroke="#7cc4ff" stroke-width="12" stroke-linecap="round" opacity=".8"/>
  </g>
  <g id="arrUp" fill="none" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" opacity="0">
    <g id="ar1"><path d="M430 1150 L430 900" stroke="#ff8a2a"/><path d="M398 940 L430 900 L462 940" stroke="#ff8a2a"/></g>
    <g id="ar2"><path d="M540 1180 L540 920" stroke="#ff8a2a"/><path d="M508 960 L540 920 L572 960" stroke="#ff8a2a"/></g>
    <g id="ar3"><path d="M650 1150 L650 900" stroke="#ff8a2a"/><path d="M618 940 L650 900 L682 940" stroke="#ff8a2a"/></g>
  </g>
  <g id="water" opacity="0">
    <path d="M230 640 C 300 545, 780 545, 840 640 C 860 700, 840 770, 770 805 C 600 860, 420 850, 290 805 C 220 770, 205 700, 230 640 Z" fill="rgba(120,200,255,.55)"/>
    <path id="wHi" d="M290 640 C 400 590, 650 590, 780 640" fill="none" stroke="rgba(255,255,255,.85)" stroke-width="12" stroke-linecap="round" stroke-dasharray="40 50"/>
  </g>
  <g id="cracks" fill="none" stroke="#dff6ff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" style="filter:drop-shadow(0 0 8px #7fd8ff)">
    <path id="ck1" d="M470 700 L440 820 L470 900 L420 1010 L450 1120" stroke-dasharray="460" stroke-dashoffset="460"/>
    <path id="ck2" d="M600 690 L640 800 L610 890 L670 990 L640 1100" stroke-dasharray="460" stroke-dashoffset="460"/>
    <path id="ck3" d="M540 720 L545 860 L510 960 L560 1060" stroke-dasharray="360" stroke-dashoffset="360"/>
    <path id="ck4" d="M420 1010 L360 1060 M670 990 L740 1030 M450 1120 L420 1200" stroke-dasharray="300" stroke-dashoffset="300"/>
  </g>
</svg>
<div class="glow" id="coolA" style="left:200px;top:480px;width:700px;height:520px;mix-blend-mode:screen;background:radial-gradient(closest-side, rgba(150,220,255,.75), rgba(120,200,255,.3) 50%, rgba(120,200,255,0))"></div>
<div class="glow" id="frostA" style="left:240px;top:520px;width:620px;height:900px;mix-blend-mode:screen;background:radial-gradient(closest-side, rgba(200,240,255,.7), rgba(160,220,255,.25) 60%, rgba(160,220,255,0))"></div>'''
# skin model low 3/4 (skin_b): top surface glow ~ (520,380); front face pink 520-1350
HEAT_B = '''<div class="glow" id="heatB" style="left:300px;top:200px;width:460px;height:380px;mix-blend-mode:screen;background:radial-gradient(closest-side, rgba(255,235,160,.95), rgba(255,140,30,.7) 45%, rgba(255,60,10,0))"></div>
<svg class="ov" viewBox="0 0 1080 1920">
  <g id="lidB" opacity="0" style="filter:drop-shadow(0 12px 10px rgba(0,0,0,.35))">
    <path d="M260 330 C 330 230, 720 220, 800 320 C 830 380, 800 450, 720 480 C 560 530, 400 520, 320 480 C 250 450, 235 390, 260 330 Z" fill="#f4f8fc"/>
    <path d="M320 320 C 420 270, 640 265, 740 310" fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round"/>
    <path d="M330 400 C 450 420, 640 420, 770 385" fill="none" stroke="#7cc4ff" stroke-width="14" stroke-linecap="round" opacity=".85"/>
  </g>
  <g id="yolk" opacity="0">
    <path d="M300 360 C 340 270, 560 260, 640 320 C 700 370, 680 450, 600 470 C 480 500, 340 480, 300 430 C 285 410, 288 380, 300 360 Z" fill="rgba(255,200,40,.82)"/>
    <ellipse cx="470" cy="370" rx="80" ry="40" fill="rgba(255,240,170,.8)"/>
  </g>
  <g id="oil" opacity="0"><path d="M600 300 C 650 250, 800 260, 820 320 C 840 380, 760 420, 680 410 C 620 400, 580 350, 600 300 Z" fill="rgba(230,170,40,.55)"/>
    <ellipse cx="700" cy="320" rx="50" ry="18" fill="rgba(255,250,210,.8)"/></g>
</svg>
<div class="glow" id="sickB" style="left:260px;top:240px;width:600px;height:700px;mix-blend-mode:multiply;background:radial-gradient(closest-side, rgba(170,190,40,.85), rgba(190,200,80,.4) 50%, rgba(255,255,255,0))"></div>
<div class="glow" id="coolB" style="left:220px;top:150px;width:640px;height:520px;mix-blend-mode:screen;background:radial-gradient(closest-side, rgba(150,220,255,.8), rgba(120,200,255,.3) 50%, rgba(120,200,255,0))"></div>'''
GERMS = ''.join(f'<div class="glow" id="gm{i}" style="left:0;top:0;width:0;height:0;opacity:0;border-radius:0"><img src="assets/img/germ.png" style="position:absolute;left:-55px;top:-55px;width:110px;filter:drop-shadow(0 6px 6px rgba(0,0,0,.35))"></div>' for i in range(1, 7))
WATER_OV = '''<svg class="ov" viewBox="0 0 1080 1920">
  <defs><clipPath id="strClip"><rect id="strRect" x="520" y="268" width="80" height="0"/></clipPath></defs>
  <g clip-path="url(#strClip)">
    <path d="M540 266 C 538 600, 544 900, 546 1180 L 592 1180 C 590 900, 590 600, 586 266 Z" fill="url(#gWater)"/>
    <path id="strHi" d="M556 268 L 560 1180" stroke="rgba(255,255,255,.95)" stroke-width="9" stroke-dasharray="70 46" stroke-linecap="round"/>
    <path id="strHi2" d="M572 268 L 575 1180" stroke="rgba(200,240,255,.8)" stroke-width="4" stroke-dasharray="40 70" stroke-linecap="round"/>
  </g>
  <g id="wsplash" opacity="0" fill="rgba(225,245,255,.9)">
    <circle id="ws1" cx="568" cy="1180" r="12"/><circle id="ws2" cx="568" cy="1180" r="9"/><circle id="ws3" cx="568" cy="1180" r="14"/><circle id="ws4" cx="568" cy="1180" r="8"/>
    <circle id="ws5" cx="568" cy="1180" r="11"/><circle id="ws6" cx="568" cy="1180" r="7"/><circle id="ws7" cx="568" cy="1180" r="10"/><circle id="ws8" cx="568" cy="1180" r="6"/>
    <ellipse id="wsheet" cx="568" cy="1190" rx="70" ry="16" fill="rgba(220,245,255,.65)"/>
  </g>
</svg>
<div class="glow" id="coolW" style="left:380px;top:1040px;width:380px;height:300px;mix-blend-mode:screen;background:radial-gradient(closest-side, rgba(150,225,255,.85), rgba(120,200,255,.3) 55%, rgba(120,200,255,0))"></div>'''
FILM_OV = '''<div id="filmSheet" style="position:absolute;left:150px;top:1180px;width:790px;height:330px;opacity:0;border-radius:18px;clip-path:inset(0 100% 0 0);transform-origin:50% 0;
  background:linear-gradient(115deg, rgba(220,240,255,.28) 0%, rgba(255,255,255,.85) 14%, rgba(210,235,255,.3) 30%, rgba(255,255,255,.75) 52%, rgba(210,235,255,.25) 70%, rgba(255,255,255,.7) 88%, rgba(220,240,255,.3) 100%);
  box-shadow: inset 0 0 0 5px rgba(255,255,255,.85), inset 0 0 30px rgba(170,215,255,.6), 0 14px 22px rgba(0,0,0,.18);"></div>'''

SCENES = [
 dict(id='tea', t0=0.0, t1=1.05, tr='out', plate='tea_macro', filt='saturate(1.35) contrast(1.08)', under='<video id="veoTea" class="plate" src="assets/veo_tea.mp4" muted playsinline data-start="0" data-duration="1.4" data-media-start="0" style="filter:saturate(1.3) contrast(1.08)"></video>', over=STEAM2),
 dict(id='stove', t0=1.05, t1=2.95, tr='whip', plate='stove_on', ghosts=True, gh=[[0.9, 0], [1.05, 1], [1.35, 0]],
      layers=[L('pot', 'pot', 545, 1050, w=640, zi=20, shadow=dict(cast=0.0, contact=0.6, cw=0.8, ch=44)),
              L('steam1', 'steam', 790, 560, w=240, zi=22, anchor=[0.5, 1], z=0.85, hidden=True, filter='brightness(1.15) opacity(.85)')], over=STEAM),
 dict(id='run', t0=2.95, t1=4.5, tr='whip', plate='floor_low',
      layers=[L('kidrun', 'kidrun', 470, 1860, h=1080, zi=20, hidden=True, shadow=dict(cast=0.0, contact=0.55, cw=0.7, ch=60))]),
 dict(id='reach', t0=4.5, t1=7.24, tr='hard', plate='stove_on',
      layers=[L('pot2', 'pot', 600, 1050, w=600, zi=20, pivot=[0.1, 0.96], shadow=dict(cast=0.0, contact=0.6, cw=0.8, ch=44)),
              L('kidarm', 'kidarm', -60, 1760, w=900, zi=30, anchor=[0.02, 0.5], pivot=[0.02, 0.5], hidden=True, filter='brightness(1.02)')],
      over=TEA_OV + STEAMF('su'), over_zi=35),
 dict(id='pour', t0=7.24, t1=9.0, tr='whip', plate='pour',
      under='<video id="veoPour" class="plate" src="assets/veo_pour.mp4" muted playsinline data-start="7.24" data-duration="2.1" data-media-start="0" style="filter:saturate(1.3) contrast(1.06)"></video>'),
 dict(id='shelf', t0=9.0, t1=11.1, tr='hard', plate='shelf',
      layers=[L('paste1', 'paste', 520, 905, w=520, zi=20, shadow=dict(cast=0.0, contact=0.5, cw=0.8, ch=26)),
              L('mumhand', 'mumhand', 1240, 860, w=860, zi=30, anchor=[1.0, 0.5], pivot=[1.0, 0.5], hidden=True)]),
 dict(id='myth1', t0=11.1, t1=13.8, tr='hard', plate='table',
      layers=[L('arm1', 'arm', 540, 1330, w=900, zi=10, shadow=SHT),
              L('paste2', 'paste', 470, 1146, w=400, zi=24, anchor=[0.02, 0.5], pivot=[0.02, 0.5], rot=0, hidden=True),
              L('egg', 'egg', 830, 1470, w=200, zi=22, hidden=True, shadow=SHT),
              L('eggb', 'eggbroken', 820, 1490, w=340, zi=22, hidden=True, shadow=SHS)],
      over=PASTE_LINE, over_zi=15),
 dict(id='myth2', t0=13.8, t1=17.38, tr='hard', plate='wall_teal',
      layers=[L('arm2', 'arm', 560, 1540, w=1000, zi=10, shadow=SHT),
              L('ice1', 'ice', 446, 1420, w=230, zi=20, hidden=True, shadow=SHS)]),
 dict(id='doc', t0=17.38, t1=20.8, tr='hard', plate='wall_yellow',
      layers=[L('stetho', 'stetho', 560, 1360, w=420, zi=12, hidden=True, shadow=SHS),
              L('pasteD', 'paste', 250, 1520, w=380, zi=20, hidden=True, shadow=SHT),
              L('eggD', 'eggbroken', 565, 1540, w=360, zi=20, hidden=True, shadow=SHS),
              L('iceD', 'ice', 860, 1530, w=250, zi=20, hidden=True, shadow=SHT)]),
 dict(id='why', t0=20.8, t1=22.55, tr='in', plate='burn_macro', ghosts=True, gh=[[22.2, 0], [22.55, 1], [22.7, 0]]),
 dict(id='heat', t0=22.55, t1=28.7, tr='rack', plate='skin_a', ghosts=True, gh=[[22.4, 0], [22.55, 1], [22.85, 0]], under=HEAT_A),
 dict(id='paste', t0=28.7, t1=32.25, tr='hard', plate='skin_b', under=HEAT_B),
 dict(id='lid', t0=32.25, t1=36.7, tr='hard', plate='skin_a', under=HEAT_A.replace('id="', 'id="L')),
 dict(id='germs', t0=36.7, t1=39.5, tr='hard', plate='skin_b', under=HEAT_B.replace('id="', 'id="G'), over=GERMS, over_zi=30),
 dict(id='ice', t0=39.5, t1=41.37, tr='whip', plate='skin_a', under=HEAT_A.replace('id="', 'id="I'),
      layers=[L('ice2', 'ice', 540, 760, w=300, zi=20, hidden=True, shadow=dict(cast=0, contact=0.5, cw=0.8, ch=40))]),
 dict(id='q', t0=41.37, t1=42.7, tr='hard', plate='wall_teal',
      layers=[L('kidq', 'kidstand', 540, 1590, h=760, zi=20, hidden=True, shadow=SHT)]),
 dict(id='tap', t0=42.7, t1=48.3, tr='hard', plate='sink',
      layers=[L('tap', 'tap', 380, 770, h=640, zi=20, shadow=dict(cast=0, contact=0.55, cw=0.6, ch=30)),
              L('lever', 'lever', 250, 338, w=280, zi=21, anchor=[0.86, 0.55], pivot=[0.86, 0.55]),
              L('arm3', 'arm', 668, 1330, w=920, zi=30, hidden=True)],
      over=WATER_OV, over_zi=25),
 dict(id='out', t0=48.3, t1=49.9, tr='hard', plate='skin_a', under=HEAT_A.replace('id="', 'id="O')),
 dict(id='jewel', t0=49.9, t1=52.4, tr='whip', plate='wall_teal',
      layers=[L('handup', 'handup', 540, 1600, h=1220, zi=10, shadow=SHT),
              L('ring', 'ring', 596, 720, w=66, zi=14, hidden=True, anchor=[0.5, 0.5]),
              L('bangle', 'bangle', 540, 1095, w=96, zi=15, hidden=True, anchor=[0.5, 0.5], rot=90),
              L('watch', 'watch', 545, 1250, w=160, zi=16, hidden=True, anchor=[0.5, 0.5])]),
 dict(id='cloth', t0=52.4, t1=54.95, tr='iris', plate='table',
      layers=[L('arm4', 'arm', 540, 1330, w=900, zi=10, shadow=SHT),
              L('cloth', 'cloth', 437, 1171, w=280, zi=14, anchor=[0.5, 0.5], pivot=[0.1, 0.5]),
              L('pinch', 'pinch', 1260, 1110, w=760, zi=30, anchor=[1.0, 0.3], pivot=[1.0, 0.3], hidden=True)]),
 dict(id='film', t0=54.95, t1=58.95, tr='hard', plate='wall_yellow',
      layers=[L('arm5', 'arm', 540, 1500, w=960, zi=10, shadow=SHT),
              L('roll', 'film', 170, 1380, w=300, zi=30, anchor=[0.5, 0.5], hidden=True)],
      over=FILM_OV, over_zi=20),
 dict(id='blister', t0=58.95, t1=60.15, tr='hard', plate='blister',
      layers=[L('needle', 'needle', 800, 700, w=420, zi=30, anchor=[0.1, 0.9], hidden=True)]),
 dict(id='card', t0=60.15, t1=66.0, tr='hard', plate='wall_teal'),
 dict(id='hosp', t0=66.0, t1=67.15, tr='hard', plate='hospital',
      layers=[L('amb', 'amb', 560, 1560, w=640, zi=20, hidden=True, shadow=dict(cast=0.2, len=0.25, skew=-40, blur=8, contact=0.6, cw=0.9, ch=40)),
              L('wh1', 'amb_wheel', 135, 300, w=118, parent='amb', attach='bd', anchor=[0.5, 0.5]),
              L('wh2', 'amb_wheel', 520, 300, w=118, parent='amb', attach='bd', anchor=[0.5, 0.5])]),
 dict(id='end', t0=67.15, t1=75.0, tr=None, plate='stove_off',
      layers=[L('pot3', 'pot', 545, 1050, w=640, zi=20, shadow=dict(cast=0.0, contact=0.6, cw=0.8, ch=44))]),
]

# depth cameras per scene: [t, x, y, k, ease(target)]  (x,y = look-at in plate px; k zoom)
CAMS = {
 'tea':   [[0.0, 540, 960, 1.22], [0.75, 540, 960, 1.2], [1.05, 540, 960, 1.04, 'i']],
 'stove': [[1.05, 545, 720, 1.5], [1.6, 545, 820, 1.06, 'o'], [2.02, 545, 800, 1.08], [2.03, 560, 560, 1.75, 'l'], [2.95, 560, 600, 1.82]],
 'run':   [[2.95, 540, 1300, 1.12], [4.0, 560, 1200, 1.16], [4.5, 640, 1100, 1.3, 'i']],
 'reach': [[4.5, 470, 1100, 1.32], [5.4, 500, 1000, 1.18], [6.3, 520, 900, 1.24], [6.85, 450, 1000, 1.12], [7.24, 430, 1000, 1.2]],
 'pour':  [[7.24, 540, 900, 1.12], [7.9, 520, 1000, 1.2], [9.0, 500, 1050, 1.3]],
 'shelf': [[9.0, 600, 900, 1.25], [10.0, 560, 900, 1.12], [11.1, 520, 900, 1.3]],
 'myth1': [[11.1, 420, 1180, 1.5], [12.0, 480, 1180, 1.38], [12.7, 620, 1200, 1.25], [13.8, 680, 1220, 1.35]],
 'myth2': [[13.8, 520, 1420, 1.45], [15.0, 520, 1400, 1.35], [16.4, 540, 1300, 1.15], [17.38, 540, 1300, 1.2]],
 'doc':   [[17.38, 540, 1350, 1.18], [18.6, 540, 1420, 1.1], [20.8, 560, 1450, 1.22]],
 'why':   [[20.8, 535, 960, 1.05], [21.6, 535, 955, 1.2], [22.25, 535, 955, 1.6], [22.62, 535, 955, 4.2, 'i']],
 'heat':  [[22.5, 490, 760, 1.6], [23.2, 520, 860, 1.18, 'o'], [24.1, 520, 820, 1.25], [26.27, 540, 900, 1.22], [26.28, 600, 1150, 1.55, 'l'], [28.7, 560, 1250, 1.35]],
 'paste': [[28.7, 520, 600, 1.2], [30.0, 520, 520, 1.32], [32.25, 520, 560, 1.22]],
 'lid':   [[32.25, 540, 900, 1.1], [33.6, 540, 820, 1.2], [35.4, 540, 800, 1.32], [36.7, 540, 820, 1.22]],
 'germs': [[36.7, 520, 520, 1.3], [38.0, 520, 450, 1.42], [39.5, 520, 520, 1.25]],
 'ice':   [[39.5, 540, 800, 1.32], [40.4, 540, 950, 1.15], [41.37, 540, 1000, 1.08]],
 'q':     [[41.37, 540, 1300, 1.25], [42.7, 540, 1250, 1.12]],
 'tap':   [[42.7, 300, 600, 1.6], [43.2, 330, 620, 1.52], [43.75, 500, 820, 1.25], [44.6, 540, 900, 1.24], [45.92, 560, 1000, 1.3], [45.93, 600, 1000, 1.05, 'l'], [48.3, 570, 1010, 1.12]],
 'out':   [[48.3, 540, 800, 1.2], [49.9, 540, 640, 1.35]],
 'jewel': [[49.9, 560, 900, 1.15], [50.9, 540, 1150, 1.25], [51.4, 540, 1000, 1.12], [52.4, 540, 950, 1.2]],
 'cloth': [[52.4, 437, 1150, 1.4], [53.8, 500, 1150, 1.3], [54.95, 470, 1150, 1.42]],
 'film':  [[54.95, 540, 1400, 1.2], [56.2, 420, 1400, 1.3], [57.6, 620, 1380, 1.3], [58.95, 540, 1350, 1.15]],
 'blister': [[58.95, 540, 935, 1.35], [59.4, 560, 940, 1.6], [60.15, 540, 950, 1.75]],
 'card':  [[60.15, 540, 960, 1.04], [62.9, 540, 1000, 1.12], [62.91, 540, 900, 1.0, 'l'], [66.0, 540, 1000, 1.1]],
 'hosp':  [[66.0, 540, 1100, 1.15], [67.15, 540, 1300, 1.3]],
 'end':   [[67.15, 545, 850, 1.45], [68.6, 545, 900, 1.3], [69.98, 545, 960, 1.18], [69.99, 545, 1000, 1.6, 'l'], [71.9, 545, 980, 1.3], [75.0, 545, 960, 1.0]],
}

# titles: (id, tIn, tL2, tOut) and text (id, colour, L1, L2, width)
TITLES = [["#T1", 0.05, 2.04, 2.9], ["#T2", 2.96, 3.56, 4.45], ["#T3", 4.52, 5.48, 6.78], ["#T4", 6.8, 6.84, 8.2],
          ["#T5", 8.22, 10.52, 11.04], ["#T6", 11.07, 11.08, 12.02], ["#T7", 12.05, 12.68, 13.78], ["#T8", 13.82, 14.2, 15.06],
          ["#T9", 15.1, 16.6, 17.32], ["#T10", 17.4, 19.24, 20.75], ["#T11", 20.8, 21.88, 22.5], ["#T12", 23.15, 25.32, 26.1],
          ["#T13", 26.14, 27.32, 28.65], ["#T14", 28.72, 30.19, 32.2], ["#T15", 32.25, 34.35, 36.65], ["#T16", 36.7, 37.71, 39.45],
          ["#T17", 39.5, 40.43, 41.33], ["#T18", 41.37, 41.78, 42.65], ["#T19", 42.7, 44.35, 45.9], ["#T20", 45.93, 45.95, 48.25],
          ["#T21", 48.3, 48.75, 49.86], ["#T22", 49.9, 51.39, 52.36], ["#T23", 52.4, 53.86, 54.9], ["#T24", 54.95, 57.73, 58.9],
          ["#T25", 58.95, 59.41, 60.1], ["#T26", 65.95, 66.02, 67.1], ["#T27", 67.15, 70.02, 71.95], ["#T28", 71.98, 72.82, None]]
TITLE_TEXT = [('T1', 'gold', 'সকালবেলা, চুলায়', 'চা ফুটছে', 0), ('T2', 'peach', 'চার বছরের', 'ছেলেটা', 700), ('T3', 'gold', 'হাত বাড়াল', 'গরম চায়ে', 0),
  ('T4', 'red', 'পাতিল', 'উল্টে পড়ল!', 0), ('T5', 'gold', 'চিৎকার! মা সবার আগে', 'কী করলেন?', 0), ('T6', 'teal', '', 'টুথপেস্ট!', 0),
  ('T7', 'peach', 'কেউ বলল', 'ডিম ভেঙে দাও', 0), ('T8', 'teal', 'কেউ বলল', 'বরফ ঘষো!', 0), ('T9', 'teal', 'ঠান্ডা লাগে, তাই ভাবি', 'কাজ হচ্ছে', 0),
  ('T10', 'red', 'কিন্তু ডাক্তাররা বলছেন', 'ক্ষত আরও গভীর!', 0), ('T11', 'gold', 'কেন? চলুন দেখি', 'চামড়ার ভেতরে', 0),
  ('T12', 'red', 'পোড়ার পরেও তাপ', 'আটকে থাকে', 0), ('T13', 'red', 'মিনিটের পর মিনিট', 'আরও ভেতরে', 0),
  ('T14', 'teal', 'টুথপেস্টের মেন্থল', 'শুধু ঠান্ডা ভাব', 0, 1380), ('T15', 'red', 'তাপ বের করে না, উল্টো', 'ঢাকনা!', 0),
  ('T16', 'peach', 'ডিম বা তেলে', 'জীবাণু ঢোকে', 0, 1380), ('T17', 'red', 'বরফ চামড়াকে', 'আরও নষ্ট করে', 0), ('T18', 'teal', 'তাহলে', 'কী করবেন?', 0),
  ('T19', 'green', '১. সাথে সাথে কলের', 'ঠান্ডা পানি', 0), ('T20', 'green', 'পুরো', '২০ মিনিট', 0), ('T21', 'teal', 'এটাই তাপটাকে', 'বের করে আনে', 0),
  ('T22', 'green', '২. আংটি, চুড়ি, ঘড়ি', 'খুলে ফেলুন', 0), ('T23', 'red', 'লেগে থাকা কাপড়', 'টানবেন না!', 0),
  ('T24', 'green', '৩. প্লাস্টিক দিয়ে', 'আলগা করে ঢাকুন', 0), ('T25', 'red', 'ফোসকা', 'গালাবেন না!', 0),
  ('T26', 'green', '৪. পানি দেওয়ার পর', 'ডাক্তারের কাছে', 0), ('T27', 'green', 'মনে রাখুন: টুথপেস্ট নয়', '২০ মিনিট পানি', 0),
  ('T28', 'gold', 'ভিডিওটা প্রতিটা', 'পরিবারকে পাঠান', 0)]

XSVG = '<svg width="300" height="300" viewBox="-150 -150 300 300"><path d="M-110 -110 L110 110 M110 -110 L-110 110" stroke="#fff" stroke-width="64" stroke-linecap="round"/><path d="M-110 -110 L110 110 M110 -110 L-110 110" stroke="#ff2d2d" stroke-width="44" stroke-linecap="round"/></svg>'
SNOW = '<svg width="120" height="120" viewBox="-60 -60 120 120"><g stroke="#e8f8ff" stroke-width="9" stroke-linecap="round" style="filter:drop-shadow(0 0 8px #6fd0ff)"><path d="M0 -50 V50 M-43 -25 L43 25 M-43 25 L43 -25"/><path d="M-12 -38 L0 -26 L12 -38 M-12 38 L0 26 L12 38" fill="none"/></g></svg>'
def clock(id, label, col='#2fbf5a'):
    return (f'<div class="clk" id="{id}"><div class="in"><svg viewBox="-150 -150 300 300"><circle r="134" fill="rgba(255,255,255,.95)" stroke="#16324a" stroke-width="10"/>'
            f'<circle id="{id}Arc" r="94" fill="none" stroke="{col}" stroke-width="76" stroke-dasharray="590.6" stroke-dashoffset="590.6" transform="rotate(-90)" opacity=".92"/>'
            + ''.join(f'<line x1="0" y1="-122" x2="0" y2="-106" stroke="#16324a" stroke-width="7" transform="rotate({a})"/>' for a in range(0, 360, 30)) +
            f'<g id="{id}Hand"><line x1="0" y1="0" x2="0" y2="-112" stroke="#16324a" stroke-width="12" stroke-linecap="round"/></g><circle r="14" fill="#16324a"/></svg></div>'
            + (f'<div class="t">{label}</div>' if label else '') + '</div>')
def prop(id, img, w, z=60, sh=None):
    return f'<div class="prop" id="{id}" style="z-index:{z}">' + (f'<div style="position:absolute;left:{-w*0.4:.0f}px;top:{sh}px;width:{w*0.8:.0f}px;height:40px;border-radius:50%;background:radial-gradient(closest-side, rgba(40,20,0,.42), rgba(40,20,0,0))"></div>' if sh else '') + f'<img src="assets/img/{img}.png" style="width:{w}px"></div>'
FACE = '<svg viewBox="0 0 170 170" width="170" height="170"><circle cx="85" cy="80" r="62" fill="#ffd9b8" stroke="#6a3d1e" stroke-width="7"/><circle cx="64" cy="72" r="7" fill="#6a3d1e"/><circle cx="106" cy="72" r="7" fill="#6a3d1e"/><path d="M62 104 Q85 120 108 104" fill="none" stroke="#6a3d1e" stroke-width="7" stroke-linecap="round"/><circle cx="120" cy="100" r="16" fill="rgba(255,80,60,.55)"/></svg>'
FG = ('\n'.join(f'<div class="xx" id="x{i}">{XSVG}</div>' for i in range(1, 9)) + '\n' +
      ''.join(f'<div class="xx" id="sn{i}">{SNOW}</div>' for i in range(1, 7)) + '\n' +
      clock('clkM', '') + clock('clk20', '২০ মিনিট') + clock('clkE', '২০ মিনিট') + '\n' +
      prop('pr_pasteE', 'paste', 520, 62, 40) +
      '''<div class="chipw" id="qm"><div class="chip" style="background:rgba(30,30,45,.92);color:#fff;font-size:230px;padding:14px 80px 0;border-radius:60px">?</div></div>
<div class="chipw" id="qm2"><div class="chip" style="background:rgba(30,30,45,.92);color:#fff;font-size:230px;padding:14px 80px 0;border-radius:60px">?</div></div>
<div class="chipw" id="okq"><div class="chip" style="background:#eaffef;color:#0b5a2a">ঠান্ডা = ভালো?</div></div>
<div class="chipw" id="share"><div class="chip" style="background:#25d366;color:#fff;font-size:62px">প্রতিটা পরিবারকে পাঠান</div></div>
<div class="chipw" id="drop"><div class="chip" style="background:#e6f6ff;color:#0b4a7a;font-size:70px">💧 ঠান্ডা পানি</div></div>
<svg class="fx" id="tick" style="left:0;top:0;width:180px;height:180px;z-index:72" viewBox="0 0 170 170"><g transform="translate(-85,-85)"></g>
  <circle cx="85" cy="85" r="78" fill="#2fbf5a" stroke="#fff" stroke-width="8"/><path d="M45 88 L75 118 L128 58" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="ring" id="rBl" style="left:0;top:0;width:260px;height:260px"></div>
<div class="ring" id="rPatch" style="left:0;top:0;width:300px;height:300px;border-color:rgba(255,90,60,.95);box-shadow:0 0 26px rgba(255,80,40,.9)"></div>
<div class="ring" id="rLid" style="left:0;top:0;width:520px;height:260px;border-radius:50%;border-color:rgba(255,90,60,.95);box-shadow:0 0 26px rgba(255,80,40,.9)"></div>
<div class="ring" id="rJ1" style="left:0;top:0;width:140px;height:140px"></div><div class="ring" id="rJ2" style="left:0;top:0;width:260px;height:260px"></div><div class="ring" id="rJ3" style="left:0;top:0;width:280px;height:280px"></div>
<div class="card" id="crit">
  <div class="k">এমন হলে ডাক্তার দেখান</div>
  <div class="row" id="cr1"><div class="ic"><img src="assets/img/kidstand.png" style="height:165px"></div><div class="v">শিশু পুড়লে</div></div>
  <div class="row" id="cr2"><div class="ic"><img src="assets/img/handup.png" style="height:165px"><div id="palmR" style="position:absolute;left:50%;top:50%;width:170px;height:170px;margin:-85px 0 0 -85px;border-radius:50%;border:8px dashed #ff3b2f;opacity:0"></div></div><div class="v">তালুর চেয়ে বড়</div></div>
  <div class="row" id="cr3"><div class="ic">''' + FACE + '''</div><div class="v">মুখে বা হাতে</div></div>
  <div class="s">সূত্র: NHS / British Red Cross</div>
</div>''')
OC = '''<div class="oc" id="ocSteam" style="width:1200px;height:1200px;left:-600px;top:-600px;mix-blend-mode:screen;background:radial-gradient(closest-side, rgba(255,255,255,.85), rgba(255,255,255,.4) 50%, rgba(255,255,255,0));filter:blur(18px)"></div>
<div class="oc" id="ocPaste" style="width:900px;height:900px;left:-450px;top:-450px"><img src="assets/img/paste.png" style="width:900px;filter:blur(26px) brightness(1.05)"></div>
<div class="oc" id="ocGlass" style="width:700px;height:2400px;left:-350px;top:-240px;background:linear-gradient(90deg, rgba(255,255,255,0) 0%, rgba(255,255,255,.28) 38%, rgba(220,240,255,.5) 50%, rgba(255,255,255,.22) 62%, rgba(255,255,255,0) 100%);filter:blur(16px);mix-blend-mode:screen"></div>
<div class="oc" id="ocWater" style="width:1000px;height:2400px;left:-500px;top:-240px;background:linear-gradient(90deg, rgba(160,220,255,0) 0%, rgba(160,220,255,.35) 40%, rgba(235,250,255,.6) 50%, rgba(160,220,255,.3) 60%, rgba(160,220,255,0) 100%);filter:blur(20px);mix-blend-mode:screen"></div>
<div class="oc" id="ocAmb" style="width:900px;height:900px;left:-450px;top:-450px"><img src="assets/img/amb.png" style="width:900px;filter:blur(28px) brightness(.9)"></div>
<div class="oc" id="ocBok" style="width:1300px;height:1300px;left:-650px;top:-650px;mix-blend-mode:screen;background:radial-gradient(circle at 30% 40%, rgba(255,214,140,.55) 0 9%, transparent 10%), radial-gradient(circle at 62% 58%, rgba(255,190,120,.45) 0 12%, transparent 13%), radial-gradient(circle at 48% 25%, rgba(255,240,200,.4) 0 6%, transparent 7%);filter:blur(10px)"></div>'''
SRC = '<div class="src" id="srcW">সূত্র: WHO</div><div class="src" id="srcN">সূত্র: NHS / British Red Cross</div>'

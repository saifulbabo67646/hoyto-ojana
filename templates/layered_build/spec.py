# Minimal spec for templates/layered_build/gen.py (exec'd, plain Python). Frame coords 1080x1920, times in video seconds.
# Assets: assets/plates/<plate>.jpg (EMPTY set, 9:16) and assets/layers/<img>.png (prep_layers.py cut-outs).
# Full real-world example: examples/burn_reference/spec.py (25 sets, 36 layers).
DUR = 12.0
DAMP = 1.0                     # <1 damps every scene camera toward its mean (use when motion mean > 8.5)
NODAMP = {'road'}              # scenes whose camera keys stay as written (dives, pull-out reveals)
SHT = dict(cast=0.22, len=0.3, skew=-40, blur=8, contact=0.55, cw=0.85, ch=40)   # objects resting on a floor/table
SHS = dict(cast=0.0, contact=0.4, cw=0.7, ch=30)                                 # soft contact only
def L(id, img, x, y, w=None, h=None, **kw):
    d = dict(id=id, img=img, x=x, y=y); d.update(kw)
    if w: d['w'] = w
    if h: d['h'] = h
    return d

# scenes: id, t0, t1, tr (transition INTO the next scene: in|out|rack|iris|whip|hard|cover|None), plate, layers
# layer kw: anchor [ax,ay] (floor objects [0.5,1]), pivot, z (parallax depth, 1 = set plane), zi (stack), hidden,
#           parent + attach ('bd' body | 'under' behind body | 'ly' ground mover, e.g. wheels), shadow, flip, rot, filter, html
SCENES = [
 dict(id='room', t0=0.0, t1=9.0, tr='whip', plate='room_set', layers=[
      L('bed', 'bed', 330, 1400, w=430, zi=10, hidden=True, shadow=dict(SHT, ch=34)),
      L('ball', 'ball', 905, 1405, w=62, zi=11, hidden=True, shadow=dict(SHT, ch=12)),
      L('car', 'car', 735, 1612, w=150, zi=16, hidden=True, shadow=SHT),
      L('cw1', 'carwheel', 30, 47, w=30, parent='car', attach='ly', anchor=[0.5, 0.5]),
      L('cw2', 'carwheel', 118, 47, w=30, parent='car', attach='ly', anchor=[0.5, 0.5]),
      L('girl', 'girl2', 260, 1700, w=300, zi=20, hidden=True, shadow=SHS),
      L('arm', 'arm2', 158, 175, w=118, parent='girl', attach='under', anchor=[0.03, 0.5], pivot=[0.03, 0.5]),
 ]),
 dict(id='road', t0=9.0, t1=12.0, tr=None, plate='road_set', layers=[
      L('bus', 'bus', -300, 1500, w=620, zi=20, shadow=SHS),
      L('bw1', 'bustyre', 120, 250, w=66, parent='bus', attach='ly', anchor=[0.5, 0.5]),
      L('bw2', 'bustyre', 500, 250, w=66, parent='bus', attach='ly', anchor=[0.5, 0.5]),
 ]),
]
# depth camera per scene: [t, x, y, k, ease] (x,y = look-at in plate px, k = zoom; ease of the segment ENDING at this key:
# s sine (default) | i in | o out | l linear). Every scene must creep (>= +4-8 % zoom or a drift).
CAMS = {
 'room': [[0.0, 545, 1110, 1.16], [5.2, 575, 1150, 1.26], [6.0, 330, 1560, 1.7, 'o'], [9.0, 360, 1540, 1.78]],
 'road': [[9.0, 540, 1300, 1.12], [12.0, 600, 1300, 1.2]],
}
# titles: [id, tIn, tL2, tOut]; text: (id, colour class gold|peach|pink|teal|green, L1, L2, target L2 width px (0 = 820), [top px])
TITLES = [["#T1", 0.05, 0.45, 4.4], ["#T2", 4.5, 4.9, 8.9], ["#T3", 9.05, 9.4, 11.9]]
TITLE_TEXT = [('T1', 'gold', 'রাতের ঘরে', 'খেলনা!', 0), ('T2', 'peach', 'ছোট্ট হাত', 'গাড়ি ঠেলে', 0), ('T3', 'teal', 'বাস চলছে', 'চাকা ঘোরে', 0)]
# screen-space props (ride the rig with parallax x1.15), foreground occluders (x2.4), source chips (outside the rig)
FG = '<div class="xx" id="x1"><svg width="300" height="300" viewBox="-150 -150 300 300"><path d="M-110 -110 L110 110 M110 -110 L-110 110" stroke="#ff2d2d" stroke-width="44" stroke-linecap="round"/></svg></div>'
OC = '<div class="oc" id="ocBokeh" style="width:900px;height:900px;left:-450px;top:-450px;mix-blend-mode:screen;background:radial-gradient(closest-side, rgba(255,240,200,.7), rgba(255,240,200,0));filter:blur(14px)"></div>'
SRC = '<div class="src" id="srcW">সূত্র: WHO</div>'

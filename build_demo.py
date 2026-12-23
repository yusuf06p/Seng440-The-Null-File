# Builds demo-local.html from index.html: a short version for the presentation.
# Every task type keeps two items per chapter, and a bar in the corner jumps to each part.
# Run python build.py first, then python build_demo.py.
s = open('index.html', encoding='utf8').read()

def rep(a, b, n=2):
    global s
    assert s.count(a) == n, (s.count(a), a)
    s = s.replace(a, b)

# Two items of each kind. The tests keep one LO1 and one LO3 question, the same in both tests.
TRIM = ("PRE.splice(0,9,PRE[0],PRE[6]);POST.splice(0,9,POST[0],POST[6]);"
        "SORT1.c.splice(0,9,SORT1.c[0],SORT1.c[2]);SORT2.c.splice(0,7,SORT2.c[0],SORT2.c[6]);"
        "DESK.train.q.splice(1);DESK.roll.q.splice(1);DESK.risk.q.splice(0,1);DESK.rev.q.splice(1);")
rep('size();if(!still)loop();gate();', TRIM + "size();if(!still)loop();window.__demo={go:(ch,sub,st)=>{start();$('hud').classList.add('on');S=Object.assign(fresh(),st||{});S.ch=ch;S.sub=sub||0;save();hud();CHAP[ch][1]()},boss:(st)=>{start();$('hud').classList.add('on');S=Object.assign(fresh(),st||{});S.ch=7;save();hud();boss(()=>go(8))},report:(st)=>{start();$('hud').classList.add('on');S=Object.assign(fresh(),st||{});S.ch=9;save();hud();report()},menu:()=>gate()};gate();")

# Mission plan: two notes.
rep('const ord=[3,0,4,1,2]', 'const ord=[3,0]')
rep('if(++i<5)', 'if(++i<ord.length)')
rep('Note ${i+1} of 5', 'Note ${i+1} of 2', 1)
rep('${i+1} / 5</h3>', '${i+1} / 2</h3>', 1)

# Vault: claim V4 (NR) and claim V7 (no average).
rep('const c=BOSS[i]', 'const c=BOSS[[3,6][i]]')
rep('++i<9?one(1):then(),i<8?', '++i<2?one(1):then(),i<1?')
rep("['lvl','lvl','best','none','skip','skip','avg','avg','avg'][i]", "['none','avg'][i]")

# Three doors become two.
i = 0
while True:
    i = s.find('function road(', i)
    if i < 0: break
    j = s.index('function tablet(', i)
    s = s[:i] + s[i:j].replace('n==3', 'n==2') + s[j:]
    i = j
rep('Three doors are still open', 'Two doors are still open', 1)
rep('Choose the three actions', 'Choose the two actions', 1)
rep('Üç kapı hâlâ açık', 'İki kapı hâlâ açık', 1)
rep('üç aksiyonu seç', 'iki aksiyonu seç', 1)

# The report shows only the outcomes that the short tests measure.
rep('[1,2,3].map(k=>', '[1,2,3].filter(k=>N[k]).map(k=>')

s = s.replace('<title>The Null File</title>', '<title>The Null File (demo)</title>', 1)
BAR = '''
<style>
#demoBar{position:fixed;right:10px;bottom:10px;z-index:99999;display:flex;flex-wrap:wrap;gap:4px;align-items:center;background:rgba(8,14,18,.92);border:1px solid #3c6e78;border-radius:8px;padding:6px 8px;font:12px/1.2 system-ui,sans-serif;color:#d8edf0;box-shadow:0 4px 18px rgba(0,0,0,.5)}
#demoBar button{background:#152830;color:#e6f7f9;border:1px solid #3c6e78;border-radius:5px;padding:4px 7px;cursor:pointer;font-size:11px}
#demoBar button:hover{background:#234452}
#demoBar .x{background:#3a1820;border-color:#8a2c40}
#demoBar.hid{display:none}
</style>
<div id="demoBar" title="Alt+H: hide or show">
<span style="opacity:.75;margin-right:2px">DEMO (2 per task):</span>
<button onclick="__dj(1)">1 Menu</button>
<button onclick="__dj(2)">2 Briefing</button>
<button onclick="__dj(3)">3 Floor 1 sort</button>
<button onclick="__dj(4)">4 Course report</button>
<button onclick="__dj(5)">5 Vault TAMAR</button>
<button onclick="__dj(6)">6 Three doors</button>
<button onclick="__dj(7)">7 Final report</button>
<button class="x" onclick="document.getElementById('demoBar').classList.add('hid')">Hide</button>
</div>
<script>
const __P={pre:[1,0],scan:4},__F=[[1,'tp3'],[1,'dp1'],[1,'np2'],[0,'rp1']],__W=['smile','mail','list','lvl'];
function __dj(n){
  const d=window.__demo; if(!d) return;
  if(n==1) d.menu();
  if(n==2) d.go(2,0,{...__P,ms:120000});
  if(n==3) d.go(3,3,{...__P,f:3,n:4,ms:300000});
  if(n==4) d.go(3,5,{...__P,f:5,n:6,wh:['title'],ms:420000});
  if(n==5) d.boss({...__P,f:12,n:13,wh:__W.slice(0,3),cl:[0,1,2,3],find:__F,ms:720000});
  if(n==6) d.go(8,0,{...__P,f:14,n:15,wh:__W,cl:[0,1,2,3],find:__F,ms:840000});
  if(n==7) d.report({...__P,post:[1,1],scan:3,f:16,n:17,wh:__W,cl:[0,1,2,3],find:__F,road:[0,2],ms:900000});
}
addEventListener('keydown',e=>{
  if(e.altKey && !e.ctrlKey && !e.metaKey){
    if(e.key>='1'&&e.key<='7'){e.preventDefault();__dj(+e.key)}
    if(e.key=='h'||e.key=='H'){e.preventDefault();document.getElementById('demoBar').classList.toggle('hid')}
  }
});
</script>
'''
i = s.rindex('</body>')
s = s[:i] + BAR + s[i:]
open('demo-local.html', 'w', encoding='utf8').write(s)
print('demo-local.html written')

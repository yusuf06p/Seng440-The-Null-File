# Builds index.html. English is the source; lang_tr.json and ui_tr.txt hold the Turkish version.
# The build stops if a sentence has no translation, so the two languages cannot drift apart.
import json,re
r=lambda f:open('src/'+f,encoding='utf8').read()
LIT=re.compile(r"'((?:[^'\\\n]|\\.)*)'")
T=json.loads(r('lang_tr.json'));used=set()
NAME=re.compile(r"^(Establish |Integrate the|Develop the|Deploy the|Provide Test|Determine,|Perform |Deliver test|Assess test|Monitor dep|Evaluate proc|Collect and|Identify non|Analyze non|Conduct peer|Testers review the test basis|Resolve issues|Test (Organization|Training|Process)|Non-Functional Testing|Peer Reviews|\d\.\d |The Null File|3\.)")
missing=[]
def lit(m):
    s=m[1].replace("\\'","'")
    if s in T:used.add(s);return "'"+T[s].replace("'","\\'")+"'"
    if re.match(r'(TMMi|TAMAR) p\. [\d, -]+$',s):return "'"+s.replace(' p. ',' s. ')+"'"
    if s.startswith('3.') and ', TMMi p. ' in s:s=s.replace(' and ',' ve ')
    if s.startswith('3.') and ', TMMi p. ' in s:return "'"+s.replace(' p. ',' s. ')+"'"
    if re.search(r'[a-zA-Z]{3,} [a-zA-Z]{2,}',s) and not NAME.match(s):missing.append(s)
    return m[0]
def turkish(data,game):
    i=game.index('const CHAP=[');j=game.index('// ---------- Start')
    head,chap,tail=game[:i],game[i:j],game[j:]
    marks=[]
    g=head+'\0'+chap+'\0'+tail
    for l in r('ui_tr.txt').strip('\n').split('\n'):
        a,b=l.split('||');assert g.count(a)==1,('interface text changed',g.count(a),a);g=g.replace(a,b)
    head,chap,tail=g.split('\0')
    out=LIT.sub(lit,data),head+LIT.sub(lit,chap)+tail
    assert not missing,('not translated',missing);assert not set(T)-used,('unused',set(T)-used)
    return out
data,game=r('data.js'),r('game.js');tdata,tgame=turkish(data,game)
WALL={'KEEPERS HQ   READY ROOM':'KEEPERS   HAZIRLIK ODASI','NEXORA  LOBBY':'NEXORA  LOBİ','FLOOR 1   PEOPLE AND PROCESS':'1. KAT   İNSANLAR VE SÜREÇ','WHO OWNS TESTING?':'TESTİN SAHİBİ KİM?','console: ?':'konsol: ?','signing: ?':'imza: ?','delivery: ?':'dağıtım: ?','FLOOR 1   TRAINING OFFICE':'1. KAT   EĞİTİM OFİSİ','TEST DESIGN TECHNIQUES':'TEST TASARIM TEKNİKLERİ','4.6 / 5':'4,6 / 5','FLOOR 1   MAIL ARCHIVE':'1. KAT   E-POSTA ARŞİVİ','FLOOR 2   SIGNING ROOM':'2. KAT   İMZA ODASI','FLOOR 2   RISK AND REVIEW ROOM':'2. KAT   RİSK VE GÖZDEN GEÇİRME','LIKELIHOOD':'OLASILIK','IMPACT':'ETKİ','PRIORITY':'ÖNCELİK','STAY SEATED':'KALKMAYIN','BASEMENT   AUDITORIUM':'BODRUM   KONFERANS SALONU'}
rooms=r('rooms.js')
for k in WALL:assert k in rooms,k
html='''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Null File</title>
<meta name="description" content="A detective game that teaches TMMi and TAMAR, in English and Turkish.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 32 32\'%3E%3Crect width=\'32\' height=\'32\' rx=\'5\' fill=\'%230c1418\'/%3E%3Cpath d=\'M9 17l5 6 10-15\' stroke=\'%23ff2f4f\' stroke-width=\'4\' fill=\'none\'/%3E%3C/svg%3E">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=Barlow:wght@400;600&family=Share+Tech+Mono&family=IBM+Plex+Mono:wght@500&display=swap">
<style>
'''+r('style.css')+'''</style>
</head>
<body>
<canvas id="cv" aria-hidden="true"></canvas>
<div id="app">
<div id="hud"><span id="chn"></span><span id="bar" aria-hidden="true"></span><span class="s"></span><button id="tb" data-tr="Tableti aç">Open tablet</button><button id="scan">Scan (3)</button><button id="snd" aria-pressed="true" data-tr="Ses açık">Sound on</button><button id="ps" data-tr="Duraklat">Pause</button></div>
<main id="sc"><section class="gate"><h1>The Null File</h1><p data-tr="Yazılım testi üzerine bir dedektif oyunu. Sen stajyersin ve bu gece gönderilebilecek tek kişi sensin.">A detective game about software testing. You are the intern, and tonight you are the only one left to send.</p><div class="row"><button class="btn" id="ct" hidden>Continue</button><button class="btn" id="go" data-tr="Yayını başlat">Begin transmission</button><button class="lk" id="rs" hidden data-tr="İlerlemeyi sıfırla">Reset progress</button></div><div class="lang" role="group" aria-label="Language / Dil"><button data-l="en" lang="en">English</button><button data-l="tr" lang="tr">Türkçe</button></div><small data-tr="Yaklaşık 40 dakika. Kulaklıkla daha iyi: yağmur, gök gürültüsü, uzaktan silah sesleri. Yumuşak ışık parlamaları var. Nexora, Keepers ve NULL kurgudur; TMMi ve TAMAR gerçektir.">About 40 minutes. Best with headphones: rain, thunder, distant shots. There are soft light flashes. Nexora, the Keepers and NULL are fiction; TMMi and TAMAR are real.</small></section></main>
</div>
<dialog id="pz" aria-label="Pause menu" data-al="Duraklatma menüsü"></dialog>
<dialog id="dlg" aria-label="Field tablet" data-al="Saha tableti"></dialog>
<script>
{
let LANG='en';try{LANG=localStorage.getItem('null-file-lang')||'en'}catch{}if(location.hash=='#tr')LANG='tr';
if(LANG=='tr'){document.documentElement.lang='tr';document.querySelectorAll('[data-tr]').forEach(e=>e.textContent=e.dataset.tr);document.querySelectorAll('[data-al]').forEach(e=>e.setAttribute('aria-label',e.dataset.al));
const W='''+json.dumps(WALL,ensure_ascii=False)+''';for(const m of['fillText','measureText']){const o=CanvasRenderingContext2D.prototype[m];CanvasRenderingContext2D.prototype[m]=function(t,...a){return o.call(this,W[t]||t,...a)}}}
'''+r('world.js')+rooms+'''
// The game, once per language. Only the chosen one runs.
const EN=()=>{
'''+data+game+'''};
const TR=()=>{
'''+tdata+tgame+'''};
(LANG=='tr'?TR:EN)();
}
</script>
</body>
</html>
'''
open('index.html','w',encoding='utf8').write(html)

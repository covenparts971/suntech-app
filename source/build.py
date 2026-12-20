import re,sys
s=open('/mnt/project-files/simulateur/index.html',encoding='utf-8').read()
import json,cgv2html
mod=open('dossier.html',encoding='utf-8').read().replace('/*CGV_HTML*/""',json.dumps(cgv2html.build(),ensure_ascii=False).replace('</','<\\/'))
mod=open('crm.html',encoding='utf-8').read()+'\n'+mod+'\n'+open('pres.html',encoding='utf-8').read()
a='const bi=sims.indexOf(best),ri=sims.indexOf(r);'
assert a in s
s=s.replace(a,a+'window.SIMU={client:S.client,commune:S.commune,mail:S.mail,kitIndex:ri,kwc:r?r.kwc:0};',1)
m='<div class="band main-band">'
assert s.count(m)==1
tabs='<style>.tabs em{font-style:normal}.tabs .sh{display:none}@media(max-width:760px){nav.tabs{position:fixed!important;top:auto!important;bottom:0!important;left:0!important;right:0!important;padding:4px 2px calc(4px + env(safe-area-inset-bottom))!important;gap:0!important;overflow:visible!important;box-shadow:0 -2px 10px rgba(0,0,0,.25)!important}nav.tabs a{flex:1 1 0!important;min-width:0!important;flex-direction:column!important;gap:2px!important;padding:6px 2px!important;border-radius:10px!important;font-size:12px!important;line-height:1.1!important;min-height:56px!important;justify-content:center!important;text-align:center!important}nav.tabs a span{width:26px!important;height:26px!important;font-size:13px!important}nav.tabs .lg{display:none!important}nav.tabs .sh{display:block!important;white-space:nowrap!important;overflow:hidden!important;text-overflow:ellipsis!important;max-width:100%!important}nav.tabs a[aria-current=page]{background:#ffffff!important;color:var(--navy)!important}body{padding-bottom:calc(72px + env(safe-area-inset-bottom))!important}#vBanner{bottom:calc(76px + env(safe-area-inset-bottom))!important}#installB{position:fixed!important;top:10px!important;right:10px!important;z-index:950!important;box-shadow:0 2px 8px rgba(0,0,0,.3)!important}.toast,#toast{bottom:calc(84px + env(safe-area-inset-bottom))!important}}</style><nav class="tabs" aria-label="Étapes"><a href="#suivi"><span>★</span><em class="lg">Tableau de bord</em><em class="sh">Suivi</em></a><a href="#simulation" aria-current="page"><span>1</span><em class="lg">Simulation</em><em class="sh">Simulation</em></a><a href="#commande"><span>2</span><em class="lg">Bon de commande</em><em class="sh">Commande</em></a><a href="#dp"><span>3</span><em class="lg">Déclaration préalable</em><em class="sh">DP</em></a><a href="#raccordement"><span>4</span><em class="lg">Consuel et EDF SEI</em><em class="sh">Consuel·EDF</em></a><button type="button" id="installB" hidden style="margin-left:auto;align-self:center;min-height:40px;padding:0 14px;border-radius:999px;border:0;background:#ffc21a;color:#1b1400;font-weight:700;font-size:15px;cursor:pointer;white-space:nowrap">Installer l&#39;appli</button></nav>\n'
s=s.replace(m,tabs+'<main id="v-simu">'+m,1)
d='<dialog id="help"'
assert s.count(d)==1
i=s.index(d)
s=s[:i]+'</main>\n'+mod+'\n'+s[i:]
s=s.replace('<title>Simulateur solaire Guyane</title>','<title>SunTech Energy – simulateur et dossiers solaires</title>',1)
s=re.sub(r'<meta name="claude:search"[^>]*>','',s,1)
def T(a,c):
    global s
    if a in s: s=s.replace(a,c)
    else: print('absent:',a[:60])
T("en autoconsommation avec revente du surplus.","en autoconsommation avec batterie.")
T(", plus le surplus revendu à EDF."," (avec la batterie). Le surplus n'est pas revendu : le contrat de rachat EDF exige un installateur qualifié.")
T("Tarif de rachat du surplus : grille EDF pour la Guyane, révisée chaque trimestre par la CRE.","Pas de revente du surplus : le contrat de rachat EDF exige un installateur qualifié (arrêté du 5 janvier 2024).")
s=re.sub(r'\{id:"rachat2?",[^\n]*\},\n','',s)
T("tar=kwc<=9?h.rachat:h.rachat2","tar=0")
T('"Vendue à EDF "','"Non utilisée "')
T(", ${eur(r1.sold)} de vente`","`")
T('${row("Revente du surplus à EDF",eur(r1.sold)+" par an")}',"")
T("revente du surplus à ${num((r.kwc<=9?S.h.rachat:S.h.rachat2)*100,2)} c€/kWh, ","sans revente du surplus, ")
PWA='<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png"><meta name="theme-color" content="#173b78"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="SunTech"><meta name="apple-mobile-web-app-status-bar-style" content="default">'
s=s.replace('</title>','</title>'+PWA,1)
SW='<script>{if("serviceWorker"in navigator&&location.protocol==="https:")addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}));let ev=null;const b=document.getElementById("installB");addEventListener("beforeinstallprompt",e=>{e.preventDefault();ev=e;b.hidden=false});b.onclick=async()=>{if(!ev)return;ev.prompt();await ev.userChoice.catch(()=>{});ev=null;b.hidden=true};addEventListener("appinstalled",()=>{b.hidden=true})}</script>\n</body>'
i=s.rindex('</body>');s=s[:i]+SW+s[i+7:]
open('out/index.html','w',encoding='utf-8').write(s)
print(len(s))

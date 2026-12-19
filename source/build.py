import re,sys
s=open('/mnt/project-files/simulateur/index.html',encoding='utf-8').read()
mod=open('dossier.html',encoding='utf-8').read()
a='const bi=sims.indexOf(best),ri=sims.indexOf(r);'
assert a in s
s=s.replace(a,a+'window.SIMU={client:S.client,commune:S.commune,mail:S.mail,kitIndex:ri,kwc:r?r.kwc:0};',1)
m='<div class="band main-band">'
assert s.count(m)==1
tabs='<nav class="tabs" aria-label="Étapes"><a href="#simulation" aria-current="page"><span>1</span>Simulation</a><a href="#commande"><span>2</span>Bon de commande</a><a href="#dp"><span>3</span>Déclaration préalable</a><a href="#raccordement"><span>4</span>Consuel et EDF SEI</a></nav>\n'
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
open('out/index.html','w',encoding='utf-8').write(s)
print(len(s))

import re,html,json
def conv(md):
    md=md.replace('\\[','[').replace('\\]',']').replace('\\*','*')
    out=[];lines=md.split('\n');i=0
    def inl(t):
        t=html.escape(t,quote=False)
        t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
        t=re.sub(r'(?<![\w*])\*(?!\s)(.+?)\*(?!\w)',r'<i>\1</i>',t)
        return t
    while i<len(lines):
        l=lines[i].rstrip()
        if not l: i+=1;continue
        if l.startswith('## '): out.append('<h3>'+inl(l[3:])+'</h3>');i+=1;continue
        if l.startswith('- '):
            items=[]
            while i<len(lines) and lines[i].startswith('- '): items.append('<li>'+inl(lines[i][2:])+'</li>');i+=1
            out.append('<ul>'+''.join(items)+'</ul>');continue
        if l.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                c=[x.strip() for x in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'-+',x) for x in c): rows.append(c)
                i+=1
            t='<table><tr>'+''.join('<th>'+inl(x)+'</th>' for x in rows[0])+'</tr>'+''.join('<tr>'+''.join('<td>'+inl(x)+'</td>' for x in r)+'</tr>' for r in rows[1:])+'</table>'
            out.append(t);continue
        out.append('<p>'+inl(l)+'</p>');i+=1
    return ''.join(out)
def build():
    md=open('cgv.md',encoding='utf-8').read()
    body=md[md.index('## Article 1'):md.index('## Annexe')]
    return conv(body)

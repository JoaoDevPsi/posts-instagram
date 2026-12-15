"""Padrao visual @psi.jaoaraujo. Uso: importar e chamar render([(html, saida.jpg), ...]).
Requer: npm i @fontsource/anton @fontsource/inter  (na pasta indicada em FONTES) e playwright.
capa(serie, titulo, sub, simbolo, n)      -> slide 1 (layout FIXO)
miolo(serie, i, n, titulo, texto, rotulo='', simbolo='', fonte='') -> slides internos
perguntas(serie, i, n, titulo, [p1, p2, p3])  |  final(serie, n, titulo, texto)
Titulos e textos aceitam <em>destaque</em>. Simbolos: SVG original, viewBox 0 0 600 520, tracos com var(--t)."""
import os, html as H
from playwright.sync_api import sync_playwright
FONTES=os.environ.get('FONTES','node_modules/@fontsource')
SERIES={ # nome: (cor do arco, cor de destaque em texto)
 'ANIME':('#E8553D','#B93A24'),'MÚSICA':('#6E63C9','#5348AE'),'LEITURA':('#D9A13B','#8A5D0C'),
 'TELA':('#2F6F9F','#24597F'),'AGORA':('#5E8F72','#3B6A4E')}
def css():
    f=os.path.abspath(FONTES); ff=lambda n,p,w:f"@font-face{{font-family:{n};src:url('file://{f}/{p}-{w}-normal.woff2');font-weight:{w}}}"
    return ff('Anton','anton/files/anton-latin',400)+''.join(ff('Inter','inter/files/inter-latin',w) for w in(400,600,700))+"""
*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#F4F1EA;color:#1C1C1C;font-family:Inter;--t:#1C1C1C;--p:#F4F1EA}
.top{position:absolute;z-index:3;top:72px;left:84px;right:84px;display:flex;justify-content:space-between;align-items:center;font-size:28px;font-weight:600}
.s{background:var(--c);color:var(--sc);font-weight:700;padding:10px 24px;border-radius:40px}
h1{font:400 var(--fs,84px)/1.17 Anton;text-wrap:balance}em{font-style:normal;color:var(--d)}
.cap{position:absolute;z-index:2;top:178px;left:84px;right:84px}.cap p{font-size:40px;line-height:1.38;margin-top:26px;max-width:860px}
.arco{position:absolute;left:150px;bottom:0;width:780px;height:610px;border-radius:390px 390px 0 0;background:var(--c)}
.arco2{position:absolute;left:104px;bottom:0;width:872px;height:656px;border-radius:436px 436px 0 0;border:5px solid var(--c)}
.sim{position:absolute;left:240px;bottom:28px;width:600px;height:520px}
svg{fill:none;stroke:var(--t);stroke-width:7;stroke-linecap:round;stroke-linejoin:round}
.m{position:absolute;left:84px;right:84px;top:160px;bottom:150px;display:flex;flex-direction:column;justify-content:center}
.m p{font-size:43px;line-height:1.45;margin-top:34px}.r{font-size:32px;font-weight:700;color:var(--d);margin-bottom:22px}
.pe{position:absolute;left:84px;right:84px;bottom:72px;display:flex;align-items:center;gap:30px;font-size:27px}.pe i{flex:1;height:10px;border-radius:9px;background:linear-gradient(90deg,var(--c) var(--w),#DCD6C9 var(--w))}
.q{display:flex;gap:34px;align-items:baseline;padding:30px 0;border-top:3px solid #1c1c1c;font-size:43px;line-height:1.36}.q b{font:400 66px/1 Anton;color:var(--d);width:42px;flex:none}
"""
def pag(serie,dentro,i,n,extra=''):
    c,d=SERIES[serie]; sc='#1C1C1C' if serie in('LEITURA','ANIME','AGORA') else '#fff'
    return f'<!DOCTYPE html><meta charset=utf-8><style>{css()}</style><body style="--c:{c};--d:{d};--sc:{sc};--w:{100*i/n:.0f}%;{extra}"><div class="top"><span>@psi.jaoaraujo</span><span class="s">{serie[0]+serie[1:].lower()}</span></div>{dentro}</body>'
def capa(serie,titulo,sub,simbolo,n):
    k=len(titulo.replace('<em>','').replace('</em>','')); fs=124 if k<34 else 108 if k<50 else 92
    return pag(serie,f'<div class="cap"><h1 style="--fs:{fs}px">{titulo}</h1><p>{sub}</p></div><div class="arco2"></div><div class="arco"></div><svg class="sim" viewBox="0 0 600 520">{simbolo}</svg>',1,n)
def pe(i,n,fonte=''): return f'<div class="pe">{f"<span>{fonte}</span>" if fonte else ""}<i></i><b>{i}/{n}</b></div>'
def miolo(serie,i,n,titulo,texto,rotulo='',simbolo='',fonte=''):
    s=f'<svg width="330" height="286" viewBox="0 0 600 520" style="margin:0 0 24px -20px">{simbolo}</svg>' if simbolo else ''
    ps=''.join(f'<p>{t}</p>' for t in([texto] if isinstance(texto,str) else texto))
    return pag(serie,f'<div class="m">{s}{f"<div class=r>{rotulo}</div>" if rotulo else ""}<h1>{titulo}</h1>{ps}</div>'+pe(i,n,fonte),i,n)
def perguntas(serie,i,n,titulo,ps): return pag(serie,f'<div class="m"><h1 style="margin-bottom:48px">{titulo}</h1>'+''.join(f'<div class="q"><b>{k+1}</b><span>{p}</span></div>' for k,p in enumerate(ps))+'</div>'+pe(i,n),i,n)
def final(serie,n,titulo,texto): return miolo(serie,n,n,titulo,[texto,'<b style="font-size:34px">João Pedro Carvalho Araújo<br>Psicólogo, CRP 03/27523</b>'])
def render(lista):
    with sync_playwright() as pw:
        b=pw.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if os.path.exists('/usr/bin/google-chrome') else {})); g=b.new_page(viewport={'width':1080,'height':1350})
        for h,o in lista:
            t=os.path.abspath('_t.html'); open(t,'w').write(h); g.goto('file://'+t); g.evaluate('document.fonts.ready')
            r=g.evaluate("""()=>{const c=document.querySelector('.cap'),m=document.querySelector('.m');if(c){return c.getBoundingClientRect().bottom<=690?'ok':'CAPA: texto invade o arco'}return m.scrollHeight<=m.clientHeight+1?'ok':'TEXTO NAO CABE'}""")
            print(o,r); g.screenshot(path=o,type='jpeg',quality=95)
        os.remove('_t.html')

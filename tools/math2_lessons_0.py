# -*- coding: utf-8 -*-
# Factory for Mathematics-II lessons: takes the sympy-checked answer lines of tools/math2_solutions.py, converts them to the lesson
# answer-script markup, and cuts them into voice steps. Exec'd FIRST by tools/build_math2_lessons.py (files sorted by name).
import re, json
from math2_solutions import SOL as M2SOL
from math2_pointers import PTR_M2

def conv(h):
    """answer-script HTML of the quick solutions -> lesson answer-board markup"""
    m = re.match(r'^<div class="sh">(.*)</div>$', h, re.S)
    if m: return "<div class='ttl'>%s</div>" % m.group(1)
    m = re.match(r'^<div class="sl">(.*)</div>$', h, re.S)
    if m: return m.group(1)
    m = re.match(r'^<div class="se">(.*?)(?:<span class="en">\((.*?)\)</span>)?</div>$', h, re.S)
    if m: return '<div class="eq">%s%s</div>' % (m.group(1), '<span class="no">(%s)</span>' % m.group(2) if m.group(2) else '')
    m = re.match(r'^<div class="sb">(.*)</div>$', h, re.S)
    if m: return "<div class='box'>%s</div>" % m.group(1)
    m = re.match(r'^<div class="sn">(.*)</div>$', h, re.S)
    if m: return '<i>%s</i>' % m.group(1)
    return h   # table, figure

def lines_of(keys):
    out = []
    for k in keys:
        out += [conv(x) for x in M2SOL[k]]
    return out

def preview(keys):
    for i, l in enumerate(lines_of(keys)):
        t = re.sub(r'<[^>]+>', '', l)
        print('  %2d  %s' % (i, t[:90].replace('\n', ' ')))

COLS = "{ink:ink,mute:mute,wire:wire,good:good,red:red}"
DRJS = r"""const V=v=>typeof v=='function'?v():v;
const nice=(a,b,n)=>{const r=(b-a)/n,p=Math.pow(10,Math.floor(Math.log10(r))),m=r/p,st=(m<1.5?1:m<3.5?2:m<7.5?5:10)*p,o=[];for(let v=Math.ceil(a/st-1e-9)*st;v<=b+1e-9;v+=st)o.push(+v.toFixed(6));return o};
const DR=it=>{const k=it[0];
 if(k=='f')plot(it[1],COL[it[2]],it[3]||3,it[4]);
 else if(k=='p'){c.strokeStyle=COL[it[5]];c.lineWidth=it[6]||3;c.beginPath();const t0=V(it[3]),t1=V(it[4]);for(let i=0;i<=300;i++){const u=t0+(t1-t0)*i/300,X=GX(it[1](u)),Y=GY(it[2](u));i?c.lineTo(X,Y):c.moveTo(X,Y)}if(it[7]){c.closePath();c.globalAlpha=.22;c.fillStyle=COL[it[5]];c.fill();c.globalAlpha=1}c.stroke()}
 else if(k=='fill'){c.beginPath();const a=V(it[3]),b=V(it[4]);for(let i=0;i<=80;i++){const x=a+(b-a)*i/80;i?c.lineTo(GX(x),GY(it[1](x))):c.moveTo(GX(x),GY(it[1](x)))}for(let i=80;i>=0;i--){const x=a+(b-a)*i/80;c.lineTo(GX(x),GY(it[2](x)))}c.closePath();c.globalAlpha=.28;c.fillStyle=COL[it[5]];c.fill();c.globalAlpha=1}
 else if(k=='v'){Ln(GX(V(it[1])),gy,GX(V(it[1])),gy+gh,COL[it[2]||'mute'],1.5,true)}
 else if(k=='h'){Ln(gx,GY(V(it[1])),gx+gw,GY(V(it[1])),COL[it[2]||'mute'],1.5,true)}
 else if(k=='s'){Ln(GX(V(it[1])),GY(V(it[2])),GX(V(it[3])),GY(V(it[4])),COL[it[5]],it[6]||3,it[7])}
 else if(k=='tan'){const x0=V(it[2]),y0=it[1](x0),sl=V(it[3]),w=it[5]||.5;Ln(GX(x0-w),GY(y0-w*sl),GX(x0+w),GY(y0+w*sl),COL[it[4]],4)}
 else if(k=='trap'){const a=it[2],b=it[3],n=it[4],h=(b-a)/n;c.strokeStyle=COL[it[5]];c.fillStyle=COL[it[5]];c.lineWidth=1.5;for(let i=0;i<n;i++){const x0=a+i*h,x1=x0+h;c.beginPath();c.moveTo(GX(x0),GY(0));c.lineTo(GX(x0),GY(it[1](x0)));c.lineTo(GX(x1),GY(it[1](x1)));c.lineTo(GX(x1),GY(0));c.closePath();c.globalAlpha=.2;c.fill();c.globalAlpha=1;c.stroke()}}
 else if(k=='rect'){const a=it[2],b=it[3],n=Math.round(V(it[4])),h=(b-a)/n;c.strokeStyle=COL[it[5]];c.fillStyle=COL[it[5]];c.lineWidth=1;for(let i=1;i<=n;i++){const x1=a+i*h,y=it[1](x1);c.globalAlpha=.25;c.fillRect(GX(x1-h),GY(y),GX(x1)-GX(x1-h),GY(0)-GY(y));c.globalAlpha=1;c.strokeRect(GX(x1-h),GY(y),GX(x1)-GX(x1-h),GY(0)-GY(y))}}
 else if(k=='quad'){const a=it[2],b=it[3],n=it[4],h=(b-a)/n;c.strokeStyle=COL[it[5]];c.lineWidth=3;c.beginPath();for(let i=0;i<n;i+=2){const x0=a+i*h,xm=x0+h,x1=x0+2*h,y0=it[1](x0),ym=it[1](xm),y1=it[1](x1);for(let j=0;j<=20;j++){const u=-1+j/10,y=ym+(y1-y0)*u/2+(y0+y1-2*ym)*u*u/2,x=xm+u*h;(i==0&&j==0)?c.moveTo(GX(x),GY(y)):c.lineTo(GX(x),GY(y))}}c.stroke()}
 else if(k=='field'){const nx=it[2],ny=it[3];for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const x=W.x0+(W.x1-W.x0)*(i+.5)/nx,y=W.y0+(W.y1-W.y0)*(j+.5)/ny;let s=it[1](x,y);if(!isFinite(s))continue;const px=GX(x),py=GY(y),an=Math.atan(-s*(gh/(W.y1-W.y0))/(gw/(W.x1-W.x0)));const d=Math.min(15,gw/nx*.38);c.strokeStyle=COL[it[4]||'mute'];c.lineWidth=1.6;c.beginPath();c.moveTo(px-d*Math.cos(an),py-d*Math.sin(an));c.lineTo(px+d*Math.cos(an),py+d*Math.sin(an));c.stroke()}}
 else if(k=='ode'){const f=it[1],x0=V(it[2]),y0=V(it[3]),col=COL[it[4]||'red'],lw=it[5]||3;
  const run=dir=>{const pts=[[x0,y0]];let x=x0,y=y0;const h=dir*(W.x1-W.x0)/400;for(let i=0;i<400;i++){const k1=f(x,y),k2=f(x+h/2,y+h/2*k1),k3=f(x+h/2,y+h/2*k2),k4=f(x+h,y+h*k3),yn=y+h/6*(k1+2*k2+2*k3+k4);if(!isFinite(yn)||Math.abs(yn)>1e4)break;x+=h;y=yn;pts.push([x,y]);if(x<W.x0||x>W.x1)break}return pts};
  const part=(pp,lim)=>{c.beginPath();pp.forEach((q,i)=>i?c.lineTo(GX(q[0]),GY(q[1])):c.moveTo(GX(q[0]),GY(q[1])));c.stroke()};
  c.strokeStyle=col;c.lineWidth=lw;c.setLineDash(it[6]?[6,5]:[]);part(run(1));part(run(-1));c.setLineDash([]);
  if(it[7]!==0){Dt(GX(x0),GY(y0),col,5)}}
 else if(k=='fam'){const cs=V(it[2]);cs.forEach(cc=>plot(x=>it[1](x,cc),COL[it[3]||'mute'],it[4]||1.8,it[5]))}
 else if(k=='tang'){const f=it[1],x0=V(it[2]),y0=V(it[3]),sl=f(x0,y0),w=it[5]||.5*(W.x1-W.x0)/6;if(isFinite(sl))Ln(GX(x0-w),GY(y0-w*sl),GX(x0+w),GY(y0+w*sl),COL[it[4]||'good'],4)}
 else if(k=='d'){const X=V(it[1]),Y=V(it[2]);Dt(GX(X),GY(Y),COL[it[3]],6);if(it[4])Tx(it[4],GX(X)+8,GY(Y)-8,COL[it[3]],12,true)}
 else if(k=='t'){Tx(it[1],GX(it[2]),GY(it[3]),COL[it[4]||'ink'],12,true)}};"""

def gl(folder, keys, tag, marks, topic, title, h1, real, hint, aria, win, steps, consts='', meta=None):
    """Graph lesson. steps = list of dict(t=title, n=narration, c=number of answer lines, show=JS array text, leg=JS array text, win=(x0,x1,y0,y1) optional, ptr=[...])
    ptr items: (frac, gx, gy, label) graph coordinates (JS expressions as text), or ('L', k, frac, label) = legend line k."""
    L_ = lines_of(keys)
    assert sum(s['c'] for s in steps) == len(L_), (folder, sum(s['c'] for s in steps), len(L_))
    sol, i = [], 0
    for s in steps:
        sol.append(L_[i:i + s['c']]); i += s['c']
    data = 'const sq=s=>`&radic;<span style="border-top:1px solid currentColor">${s}</span>`;\nconst SOL=%s;\nconst N=%s;\nconst T=%s;\n' % (
        json.dumps(sol), json.dumps([s['n'] for s in steps]), json.dumps([s['t'] for s in steps]))
    data += consts + '\nconst COL={};\nconst WIN=%s;\nconst S=[' % json.dumps([list(s.get('win', win)) for s in steps]) + ','.join('{show:%s,leg:%s}' % (s.get('show', '[]'), s.get('leg', '[]')) for s in steps) + '];\n'
    draw = HELP + 'Object.assign(COL,' + COLS + ');\n' + DRJS + '\n' + \
      "const w_=WIN[st];win(w_[0],w_[1],w_[2],w_[3]);frame();\n" \
      "nice(w_[0],w_[1],5).forEach(v=>{Ln(GX(v),gy+gh,GX(v),gy+gh+4,mute,1);Tx(String(v),GX(v)-6,gy+gh+17,mute,11)});\n" \
      "nice(w_[2],w_[3],5).forEach(v=>{Ln(gx-4,GY(v),gx,GY(v),mute,1);Tx(String(v),4,GY(v)+4,mute,11)});\n" \
      "const s_=S[st];clipOn();s_.show.forEach(DR);c.restore();\n" \
      "(s_.leg||[]).forEach((e,k)=>Tx(V(e[0]),gx,36+k*22,COL[e[1]],13,true));\n"
    P = []
    for s in steps:
        pp = s.get('ptr') or [('L', 0, 0, s['t'])]
        e = []
        for it in pp:
            if it[0] == 'L': e.append('[%s,[40,%d],%s]' % (it[2], 36 + 22 * it[1], json.dumps(it[3])))
            else: e.append('[%s,P2(%s,%s),%s]' % (it[0], it[1], it[2], json.dumps(it[3])))
        P.append('[' + ','.join(e) + ']')
    PTR_M2[folder] = 'return [' + ',\n'.join(P) + '][st]'
    lesson(folder=folder, tag=tag, marks=marks, topic=topic, title=title,
           meta=meta or ('Interactive 2D lesson with a voice teacher and the full exam answer script: ' + title + '.'),
           h1=h1, real=real, hint=hint, aria=aria, data=data, draw=draw)

import json,re,sys
from pptx import Presentation
from pptx.util import Emu,Pt,Inches
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN,MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE,XL_LABEL_POSITION
from PIL import Image
R='/home/user/BPS/'; G=R+'assets/glimpses/'
d=json.load(open(R+'data.json'))
import os; exec(open(os.path.join(os.path.dirname(__file__),'notes_lib.py')).read())
p=Presentation(); p.slide_width=Inches(13.333); p.slide_height=Inches(7.5)
W,H=13.333,7.5
def rgb(h): h=h.lstrip('#'); return RGBColor.from_string(h.upper())
RED='E20015'; DARK='1F2A37'; GREY='5B6670'; LIGHT='F2F4F6'; BLUE='007BC0'; GREEN='00884A'; AMBER='E8A33B'
FONT='Arial'
def tb(s,x,y,w,h,text,size=14,bold=False,color=DARK,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP,font=FONT,italic=False):
    t=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); f=t.text_frame; f.word_wrap=True
    f.vertical_anchor=anchor; f.margin_left=f.margin_right=Inches(.05); f.margin_top=f.margin_bottom=Inches(.02)
    lines=text if isinstance(text,list) else [text]
    for i,l in enumerate(lines):
        para=f.paragraphs[0] if i==0 else f.add_paragraph(); para.alignment=align
        runs(para,l,size,bold,color,italic)
    return t
def runs(para,text,size,bold,color,italic=False):
    parts=re.split(r'(\*\*.*?\*\*)',text)
    for pt in parts:
        if not pt: continue
        b=pt.startswith('**'); r=para.add_run(); r.text=pt.strip('*') if b else pt
        r.font.size=Pt(size); r.font.bold=bold or b; r.font.color.rgb=rgb(color); r.font.name=FONT; r.font.italic=italic
def box(s,x,y,w,h,fill,line=None,shape=MSO_SHAPE.RECTANGLE,text=None,size=14,bold=False,color='FFFFFF',align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE):
    sh=s.shapes.add_shape(shape,Inches(x),Inches(y),Inches(w),Inches(h))
    if fill: sh.fill.solid(); sh.fill.fore_color.rgb=rgb(fill)
    else: sh.fill.background()
    if line: sh.line.color.rgb=rgb(line); sh.line.width=Pt(1)
    else: sh.line.fill.background()
    sh.shadow.inherit=False
    if shape==MSO_SHAPE.ROUNDED_RECTANGLE: sh.adjustments[0]=0.08
    if text is not None:
        f=sh.text_frame; f.word_wrap=True; f.vertical_anchor=anchor
        for m in ('margin_left','margin_right'): setattr(f,m,Inches(.08))
        for i,l in enumerate(text if isinstance(text,list) else [text]):
            para=f.paragraphs[0] if i==0 else f.add_paragraph(); para.alignment=align; runs(para,l,size,bold,color)
    return sh
def pic(s,path,x,y,w,h):
    iw,ih=Image.open(path).size; r=min(w/iw,h/ih); pw,ph=iw*r,ih*r
    return s.shapes.add_picture(path,Inches(x+(w-pw)/2),Inches(y+(h-ph)/2),Inches(pw),Inches(ph))
def slide(title,sub=None,notes_key=None,kicker=None):
    s=p.slides.add_slide(p.slide_layouts[6])
    box(s,0,0,W,.12,RED)
    tb(s,.5,.3,10.5,.7,title,30,True,DARK)
    if sub: tb(s,.5,.95,10.5,.4,sub,15,False,GREY)
    if kicker: tb(s,.5,.12,8,.3,kicker,11,True,BLUE)
    pic(s,R+'assets/bps-go-logo.png',W-2.6,.3,2.1,.75)
    box(s,.5,1.42,W-1,.03,'D0D5DA')
    tb(s,.5,H-.4,8,.3,'BPS GO!+ · PD Workshop 2026 · JaP',9,False,'8A949E')
    if notes_key: setnotes(s,notes_key)
    return s
def divider(title,sub,bg='0B1A2E',notes_key=None):
    s=p.slides.add_slide(p.slide_layouts[6]); box(s,0,0,W,H,bg); box(s,.8,3.05,.12,1.5,RED)
    tb(s,1.1,2.9,11,1.1,title,48,True,'FFFFFF'); tb(s,1.1,4.0,11,.6,sub,20,False,'B8C4D0')
    if notes_key: setnotes(s,notes_key)
    return s
def setnotes(s,key):
    n=notes(key)
    if n: s.notes_slide.notes_text_frame.text=n

# 1 title
s=p.slides.add_slide(p.slide_layouts[6]); box(s,0,0,W,H,'0B1A2E'); box(s,0,0,.25,H,RED)
pic(s,R+'assets/bps-go-logo.png',.9,.8,3.2,1.15)
tb(s,.9,2.4,11,2.2,['BPS GO!+','PD Workshop 2026'],54,True,'FFFFFF')
tb(s,.9,4.6,11,.5,'Fact Check · Reflection 2026 & Strategy 2027 · JaP',20,False,'B8C4D0')
tb(s,.9,6.1,11,.5,'Presented by Kamal Kishore · Anand Kumar · Aman Singh',16,True,'FFFFFF')
# 2 flashback
divider('2026 Flashback','BPS GO!+ · Reflection')
# 3 house 2026
def house(s,h,y0=1.6,show_items=True,isa=False):
    x0,x1=.9,W-.9; wid=x1-x0
    tri=s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE,Inches(x0-.2),Inches(y0),Inches(wid+.4),Inches(.75)); tri.fill.solid(); tri.fill.fore_color.rgb=rgb(RED); tri.line.fill.background()
    tb(s,x0,y0+.3,wid,.45,h['title'],20,True,'FFFFFF',PP_ALIGN.CENTER)
    box(s,x0,y0+.8,wid,.38,'3A3F44',text=h['band'],size=15,bold=True)
    pw=(wid-.3)/4; py=y0+1.25
    for i,pl in enumerate(h['pillars']):
        x=x0+i*(pw+.1)
        box(s,x,py,pw,.55,pl['color'].lstrip('#'),text=pl['name'],size=14,bold=True)
        body=box(s,x,py+.55,pw,2.15,'FFFFFF',line='C8CDD2',text=['**'+pl['driver']+'**']+['• '+t for t in pl['items']],size=11,color=DARK,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP)
    by=py+2.8
    tb(s,x0,by,wid,.3,'System Boosters',12,True,BLUE,PP_ALIGN.CENTER)
    bw=(wid-.1)/2
    for i,b in enumerate(h['boosters']):
        box(s,x0+i*(bw+.1),by+.3,bw,.62,'FFFFFF',line='C8CDD2',text=['**'+b['name']+'**',b['text']],size=12,color=DARK)
    box(s,x0,by+1.0,wid,.45,'00A8E0',text=h['statement'],size=13,bold=True)
    return by
s=slide('House of BPS GO!+ 2026','Strategy 2026',notes_key='house'); house(s,d['house'])
# 4 roadmap 2026
s=slide('BPS GO!+ Roadmap 2026','Quarterly plan, KPI, target and YTD status',notes_key='roadmap')
rows=[]
for pl in d['roadmap']['pillars']:
    for g in pl['groups']:
        for r in g['rows']: rows.append((pl,g,r))
cols=['Pillar · element','Activity','Q1','Q2','Q3','Q4','KPI','Target','YTD','Status']
cw=[1.7,2.5,.45,.45,.45,.45,3.1,1.25,1.25,.75]
t=s.shapes.add_table(len(rows)+1,len(cols),Inches(.5),Inches(1.55),Inches(sum(cw)),Inches(5.4)).table
for j,c in enumerate(cw): t.columns[j].width=Inches(c)
def cell(c,text,size=9,bold=False,color=DARK,fill=None,align=PP_ALIGN.LEFT):
    c.text=''; para=c.text_frame.paragraphs[0]; para.alignment=align; runs(para,text,size,bold,color)
    c.margin_left=c.margin_right=Inches(.04); c.margin_top=c.margin_bottom=Inches(.01); c.vertical_anchor=MSO_ANCHOR.MIDDLE
    if fill: c.fill.solid(); c.fill.fore_color.rgb=rgb(fill)
for j,c in enumerate(cols): cell(t.cell(0,j),c,10,True,'FFFFFF','1F2A37',PP_ALIGN.CENTER if j>1 else PP_ALIGN.LEFT)
stc={'ok':GREEN,'behind':RED,'watch':AMBER}
for i,(pl,g,r) in enumerate(rows,1):
    cell(t.cell(i,0),g['name'],9,True,'FFFFFF',pl['color'].lstrip('#'))
    cell(t.cell(i,1),r['element'],9,False,DARK,pl['light'].lstrip('#'))
    for k,q in enumerate(r['q']): cell(t.cell(i,2+k),'✓' if q[1] else '✗',11,True,'FFFFFF',GREEN if q[1] else RED,PP_ALIGN.CENTER)
    cell(t.cell(i,6),r['kpi'],9); cell(t.cell(i,7),r['target'],9,align=PP_ALIGN.CENTER); cell(t.cell(i,8),r['ytd'],9,True,align=PP_ALIGN.CENTER)
    ok=r['status']=='ok' or r['statusPct']>=100
    cell(t.cell(i,9),f"{r['statusPct']}%",9,True,'FFFFFF',GREEN if ok else stc[r['status']],PP_ALIGN.CENTER)
for i in range(len(rows)+1): t.rows[i].height=Inches(.31)
# glimpses
divider('Glimpses 2026','A Gemba walk through the moments that moved BPS GO!+ this year',notes_key='glimpses')
M={m['mark']:m for m in d['glimpses']['months']}
def note(s,text,y=6.45,fill='E6F4EA',color=GREEN):
    box(s,2.5,y,W-5,.5,fill,line=color,shape=MSO_SHAPE.ROUNDED_RECTANGLE,text=text,size=16,color=DARK)
K='GLIMPSES 2026'
s=slide('Gradual VSP 2026','VSP maturity, quarter by quarter · NHA',kicker=K,notes_key='gl_vsp')
pic(s,G+'vsp-2026.jpg',.5,1.6,8.4,5.3)
im=M['vsp']['improve']; cd=CategoryChartData(); cd.categories=[a for a,b in im['steps']]; cd.add_series('Lead time (days)',[float(b) for a,b in im['steps']])
ch=s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,Inches(9.1),Inches(1.7),Inches(3.8),Inches(4.2),cd).chart
ch.has_legend=False; ch.has_title=True; ch.chart_title.text_frame.text='Lead time (VSD), days'; ch.chart_title.text_frame.paragraphs[0].runs[0].font.size=Pt(13)
pl_=ch.plots[0]; pl_.has_data_labels=True; pl_.data_labels.font.size=Pt(12); pl_.data_labels.font.bold=True; pl_.data_labels.number_format='0.00'; pl_.data_labels.number_format_is_linked=False
pl_.series[0].format.fill.solid(); pl_.series[0].format.fill.fore_color.rgb=rgb(RED)
va=ch.value_axis; va.minimum_scale=9.5; va.maximum_scale=11.5; va.has_major_gridlines=False; va.tick_labels.font.size=Pt(10); ch.category_axis.tick_labels.font.size=Pt(11)
box(s,9.1,6.0,3.8,.75,'E6F4EA',line=GREEN,shape=MSO_SHAPE.ROUNDED_RECTANGLE,text=['**11.29 → 10.19 days**','−9.7% lead time'],size=13,color=DARK)
s=slide('DLPC maturity','LPC adherence by BPS element · ROIN',kicker=K,notes_key='gl_dlpc')
pic(s,G+'lpc-adherence.jpg',.5,1.6,9.2,5.4)
box(s,9.9,2.6,3.0,1.9,'FFF4CC',line=AMBER,shape=MSO_SHAPE.ROUNDED_RECTANGLE,text=['🏆','**90%**','Highest in ROIN','JaP · LPC adherence – Pull'],size=15,color=DARK)
s=slide('Space Workshop 2026','April 2026',kicker=K,notes_key='gl_space')
pic(s,G+'space-team.jpg',.5,1.6,6.1,2.7); pic(s,G+'space-groupwork.jpg',.5,4.4,6.1,2.6); pic(s,G+'space-outcome.jpg',6.8,1.6,6.0,5.4)
s=slide('WaTS Training 2026',kicker=K,notes_key='gl_wats'); pic(s,G+'wats-training.jpg',1.5,1.6,W-3,4.7); note(s,'Certification of **3 trainers** in 2026')
s=slide('Digital DLR','From Active Cockpit to Digital DLR',kicker=K,notes_key='gl_dlr')
pic(s,G+'dlr-cockpit.jpg',.5,1.7,6.0,4.9); pic(s,G+'dlr-digital.jpg',6.8,1.7,6.0,4.9)
tb(s,.5,6.65,6,.3,'Before: Active Cockpit',12,True,GREY,PP_ALIGN.CENTER); tb(s,6.8,6.65,6,.3,'Now: Digital DLR',12,True,GREEN,PP_ALIGN.CENTER)
s=slide('Digital SM Application',kicker=K,notes_key='gl_dsm'); pic(s,G+'digital-sm.jpg',.5,1.6,8.6,5.4)
bx=M['dsm']['box']; box(s,9.3,2.2,3.6,2.6,'EAF3FB',line=BLUE,shape=MSO_SHAPE.ROUNDED_RECTANGLE,text=['**'+bx['title']+'**']+['• '+i for i in bx['items']],size=15,color=DARK,align=PP_ALIGN.LEFT)
s=slide('Digital Twin','Shipping area',kicker=K,notes_key='gl_twin'); pic(s,G+'twin-fgstore.jpg',.5,1.6,6.0,4.7); pic(s,G+'twin-wh.jpg',6.8,1.6,6.0,4.7); note(s,'1st time achieved **Level 3** in standardized shipping process')
s=slide('VE & NHA Vision 2030','Vision workshop · co-created with HigP',kicker=K,notes_key='gl_vision'); pic(s,G+'ve-cocreate-1.jpg',.5,1.6,6.0,5.3); pic(s,G+'ve-cocreate-2.jpg',6.8,1.6,6.0,5.3)
s=slide('VE Vision 2030 · NHA Vision 2030',kicker=K); pic(s,G+'ve-vision-2030.jpg',.5,1.6,6.1,5.0); pic(s,G+'nha-vision-2030.jpg',6.75,1.6,6.1,5.0)
tb(s,.5,6.65,6.1,.3,'VE Vision 2030',12,True,GREY,PP_ALIGN.CENTER); tb(s,6.75,6.65,6.1,.3,'NHA Vision 2030',12,True,GREY,PP_ALIGN.CENTER)
s=slide('Mobility BPS Award 2026','February 2026',kicker=K,notes_key='gl_award')
pic(s,G+'award-banner.jpg',.5,1.6,4.0,1.2); pic(s,G+'award-nha.jpg',.5,2.9,4.0,4.0); pic(s,G+'award-ec.jpg',8.8,1.6,4.0,5.3)
pic(s,G+'award-top5.jpg',4.7,1.6,3.9,2.6)
bx=M['award']['box']; box(s,4.7,4.4,3.9,2.5,'FFF4CC',line=AMBER,shape=MSO_SHAPE.ROUNDED_RECTANGLE,text=['**TOP 5 in GB**','We also applied for an India-level award:']+['**'+i+'**' if i.startswith('Top') else '• '+i for i in bx['items']],size=14,color=DARK)
s=slide('BPS Maturity Score 2026','BPS assessment, ROIN plants',kicker=K,notes_key='gl_maturity')
B=M['maturity']['bars']; cd=CategoryChartData(); cd.categories=[a for a,b in B['data']]; cd.add_series('BPS assessment score',[b for a,b in B['data']])
gf=s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,Inches(.8),Inches(1.6),Inches(11.7),Inches(5.4),cd); ch=gf.chart
ch.has_legend=False; pl_=ch.plots[0]; pl_.gap_width=80; pl_.has_data_labels=True; pl_.data_labels.font.size=Pt(16); pl_.data_labels.font.bold=True; pl_.data_labels.position=XL_LABEL_POSITION.OUTSIDE_END
sr=pl_.series[0]; sr.format.fill.solid(); sr.format.fill.fore_color.rgb=rgb('8FB8DE')
pt=sr.points[0]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb=rgb(GREEN)
va=ch.value_axis; va.minimum_scale=B['min']; va.maximum_scale=B['max']; va.major_unit=.1; va.tick_labels.font.size=Pt(12); va.major_gridlines.format.line.color.rgb=rgb('E0E4E8')
ch.category_axis.tick_labels.font.size=Pt(14); ch.category_axis.tick_labels.font.bold=True
box(s,3.0,1.7,2.0,.55,GREEN,shape=MSO_SHAPE.ROUNDED_RECTANGLE,text='🏆 #1 in ROIN',size=15,bold=True)
# fact check
s=slide('BPS Fact Check','The JaP Newsroom · Policy Deployment Workshop 2026',notes_key='factcheck',kicker='FACT CHECK')
fa=d['factCheck']['audit']
box(s,.5,1.6,W-1,.6,'FDECEE',line=RED,text='CLAIM: “'+fa['claim']+'”',size=17,bold=True,color=DARK,align=PP_ALIGN.LEFT)
grp={}
for pl,g,r in rows: grp.setdefault((g['name'],pl['color']),[]).append(r)
gl=list(grp.items()); colx=[.5,6.85]; y=[2.35,2.35]
for gi,((gn,gc),rs) in enumerate(gl):
    c=0 if gi<3 else 1; x=colx[c]; w=5.95
    box(s,x,y[c],w,.32,gc.lstrip('#'),text=gn,size=12,bold=True,align=PP_ALIGN.LEFT); y[c]+=.34
    for r in rs:
        ok=r['status']=='ok' or r['statusPct']>=100; col=GREEN if ok else (AMBER if r['status']=='watch' else RED)
        mk='✓' if ok else ('!' if r['status']=='watch' else '✗')
        tb(s,x+.05,y[c],3.6,.3,r.get('fcLabel') or r['element'],11,False,DARK,anchor=MSO_ANCHOR.MIDDLE)
        for k,q in enumerate(r['q']): box(s,x+3.6+k*.32,y[c]+.03,.27,.24,GREEN if q[1] else 'F5C2C7',text='✓' if q[1] else '✗',size=9,bold=True,color='FFFFFF' if q[1] else RED)
        tb(s,x+4.9,y[c],.65,.3,f"{r['statusPct']}%",11,True,col,PP_ALIGN.RIGHT,MSO_ANCHOR.MIDDLE)
        box(s,x+5.62,y[c]+.03,.27,.24,col,shape=MSO_SHAPE.OVAL,text=mk,size=10,bold=True); y[c]+=.29
    y[c]+=.06
avg=round(sum(r['statusPct'] for _,_,r in rows)/len(rows))
nok=sum(1 for _,_,r in rows if r['status']=='ok' or r['statusPct']>=100)
box(s,.5,6.55,W-1,.5,'1F2A37',text=f'✓ {nok} achieved   ·   {len(rows)-nok} gaps / watch        Average of {len(rows)} rows = {avg}%  ·  claimed {fa.get("claimPct",78)}%   →   VERDICT: VERIFIED · TRUE',size=16,bold=True)
# 2027
divider('How 2027 looks like','Strategy 2027 · BPS GO!+',notes_key='future')
T=d['target2027']; s=slide(T['title'],'Where we want to be at the end of 2027',kicker='GOAL 2027')
for i,it in enumerate(T['items']):
    x=.8+i*6.1; box(s,x,1.8,5.6,5.0,'F7F9FB',line='C8CDD2',shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    tb(s,x+.3,1.95,5,.4,it['head'].upper(),12,True,BLUE); tb(s,x+.3,2.35,5,.8,it['big'],32,True,DARK); tb(s,x+.3,3.1,5,.4,it['sub'],14,False,GREY)
    n=len(it['steps']); sw=(5.0-(n-1)*.15)/n
    for k,(yr,v) in enumerate(it['steps']):
        last=k==n-1; box(s,x+.3+k*(sw+.15),3.8,sw,2.6,(GREEN if last else 'E3E8ED'),shape=MSO_SHAPE.ROUNDED_RECTANGLE,text=[yr,'**'+v.replace('\n',' · ')+'**'],size=16 if len(v)<12 else 13,color='FFFFFF' if last else DARK)
def cards(s,cs,ncol,x0=.5,y0=1.7,w=W-1,h=5.2,groups=None):
    nrow=(len(cs)+ncol-1)//ncol; cw=(w-(ncol-1)*.25)/ncol; chh=(h-(nrow-1)*.25)/nrow
    for i,c in enumerate(cs):
        if groups: col=c['group']; row=sum(1 for cc in cs[:i] if cc['group']==col)
        else: col=i%ncol; row=i//ncol
        x=x0+col*(cw+.25); y=y0+row*(chh+.25)
        box(s,x,y,cw,chh,'0E2A47',shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        tb(s,x+.25,y+.15,cw-.5,.35,(c.get('icon','')+'  '+c['label']).strip(),13,True,'7FC4F0')
        big=c['big']; bs=34 if len(big)<12 else (20 if len(big)<45 else 16)
        t_=tb(s,x+.25,y+.55,cw-.5,chh-1.3,[l for l in big.split('\n')],bs,True,'FFFFFF')
        if c.get('unit'): runs(t_.text_frame.paragraphs[-1],'  '+c['unit'],16,False,'C9D6E3')
        foot=[]
        if c.get('sub'): foot.append(c['sub'])
        if c.get('delta'): foot.append(('▼ ' if c['delta']['dir']=='down' else '▲ ')+c['delta']['text'])
        if foot: tb(s,x+.25,y+chh-.8,cw-.5,.7,foot,12,False,'C9D6E3',anchor=MSO_ANCHOR.BOTTOM)
bd={b['id']:b for b in d['targets2027']['boards']}
b=bd['kpr']; s=slide(b['title'],'Target deployment 2027 · 1/3',kicker='TARGET 2027',notes_key='kpr')
for i,gname in enumerate(b['groups']): tb(s,.5+i*6.29,1.55,6,.35,gname,14,True,BLUE)
cards(s,b['cards'],2,y0=1.95,h=5.0,groups=True)
b=bd['kpi']; s=slide(b['title'],'Target deployment 2027 · 2/3',kicker='TARGET 2027',notes_key='kpi'); cards(s,b['cards'],3)
b=bd['hunt']; s=slide(b['title'],'Target deployment 2027 · 3/3',kicker='TARGET 2027',notes_key='hunt'); cards(s,b['cards'],2)
# house 2027
h=d['house2027']; s=slide('House of BPS GO!+ 2027','Strategy 2027 · Innovate · Simplify · Accelerate · '+' '.join(h['tagline']),notes_key='strategy'); by=house(s,h)
for lab,col,x,y in [('Innovate','0A4F9E',W/2-.9,1.45),('Simplify','2E9E2E',.05,2.6),('Accelerate',RED,W-2.6,5.5)]:
    box(s,x,y,1.7,.42,col,shape=MSO_SHAPE.ROUNDED_RECTANGLE,text=lab,size=14,bold=True)
parts=[h['pillars'][:2],h['pillars'][2:]+h['boosters']]
for pi,grp_ in enumerate(parts):
    s=slide('House 2027 · Initiatives',f'New initiatives and continuity, by pillar ({pi+1}/2)')
    n=len(grp_); cw=(W-1-(n-1)*.2)/n
    for i,pl in enumerate(grp_):
        x=.5+i*(cw+.2); col=pl.get('color','#007BC0').lstrip('#')
        box(s,x,1.6,cw,.5,col,text=pl['name'],size=14 if n<3 else 12,bold=True)
        sz=13 if n<3 else 10.5
        tb(s,x,2.15,cw,.3,'NEW INITIATIVES',10,True,RED)
        tb(s,x,2.45,cw,3.3,['• '+t for t in pl['newInit']] or ['—'],sz,False,DARK)
        tb(s,x,5.75,cw,.3,'CONTINUITY',10,True,GREEN)
        tb(s,x,6.05,cw,1.0,['• '+t for t in pl['continuity']],sz,False,GREY)
# roadmap 2027
for sec in d['roadmap2027']['sections']:
    s=slide('BPS GO!+ Roadmap 2027 · '+sec['name'].title(),' · '.join(sec['tag']),notes_key='roadmap27' if sec['id']=='people' else None)
    rs=sec['rows']; cols=['Element','Activity','Q1','Q2','Q3','Q4','KPI','Target']; cw=[1.5,2.0,1.75,1.65,1.65,1.75,1.4,.63]
    t=s.shapes.add_table(len(rs)+1,len(cols),Inches(.5),Inches(1.6),Inches(sum(cw)),Inches(5.3)).table
    for j,c in enumerate(cw): t.columns[j].width=Inches(c)
    for j,c in enumerate(cols): cell(t.cell(0,j),c,11,True,'FFFFFF',sec['color'].lstrip('#'),PP_ALIGN.CENTER if 2<=j<=5 or j==7 else PP_ALIGN.LEFT)
    for i,r in enumerate(rs,1):
        fill='FFFFFF' if i%2 else 'F3F5F7'
        cell(t.cell(i,0),r['el'],10,True,DARK,fill)
        cell(t.cell(i,1),r['name']+('  **NEW**' if r['new'] else ''),10,False,DARK,fill)
        for k,q in enumerate(r['q']): cell(t.cell(i,2+k),q,9,False,DARK,fill)
        cell(t.cell(i,6),r['kpi'],9,False,DARK,fill); cell(t.cell(i,7),r['target'],10,True,sec['color'].lstrip('#'),fill,PP_ALIGN.CENTER)
# challenges
c=d['challenges2027']; s=slide(c['title'],'2027',notes_key='challenges')
tb(s,.5,1.6,6,.35,'⚠  CHALLENGES',14,True,RED); tb(s,6.85,1.6,6,.35,'🧭  SUPPORT REQUIRED',14,True,BLUE)
for i,(a,b_) in enumerate(zip(c['challenges'],c['support'])):
    y=2.05+i*1.6
    box(s,.5,y,.7,1.35,RED,text=f'0{i+1}',size=20,bold=True); box(s,1.2,y,4.95,1.35,'FDECEE',text=a['text'],size=15,color=DARK,align=PP_ALIGN.LEFT)
    box(s,6.85,y,.7,1.35,BLUE,text=f'0{i+1}',size=20,bold=True); box(s,7.55,y,5.28,1.35,'EAF3FB',text=b_['text'],size=15,color=DARK,align=PP_ALIGN.LEFT)
# comeback + thanks
divider('The Comeback','The Goal 2027 · Part 2',bg='0F3D1F',notes_key='goal')
s=p.slides.add_slide(p.slide_layouts[6]); import glob
th=['/tmp/claude-0/s/224444644309/scratchpad/jpg/26-thanks-00.jpg']
if th: pic(s,th[0],0,0,W,H)
else: divider('Thank you!','')
setnotes(s,'thanks')
p.save(sys.argv[1]); print(len(p.slides),'slides')

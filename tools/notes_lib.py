md='/home/user/BPS/docs/our-speech-cleaned.md'
txt=open(md).read(); secs={}; cur=None
for line in txt.splitlines():
    m=re.match(r'^#{2,3} (.*)',line)
    if m: cur=m.group(1).strip(); secs[cur]=[]; continue
    if cur and line.strip()!='---': secs[cur].append(line)
def find(key):
    for k,v in secs.items():
        if k.startswith(key) or key in k: return '\n'.join(v).strip()
    return ''
MAP={'house':['1 ·'],'roadmap':['2 ·'],'glimpses':['3 ·'],'gl_vsp':['VSP Maturity'],'gl_dlpc':['DLPC Maturity'],
'gl_space':['Space Workshop'],'gl_wats':['WaTS'],'gl_dlr':['Digital DLR'],'gl_dsm':['Digital SM'],'digitalsm':['Digital SM example'],
'gl_twin':['Digital Twin'],'gl_vision':['VE & NHA'],'gl_award':['Mobility'],'gl_maturity':['BPS Maturity Score'],'factcheck':['4 ·'],
'future':['5 ·','6 ·'],'kpr':['7 ·'],'kpi':['8 ·'],'hunt':['9 ·'],'strategy':['10 ·'],'roadmap27':['11 ·'],'challenges':['12 ·'],
'goal':['13 ·'],'thanks':['14 ·']}
def notes(ch):
    t='\n\n'.join(find(k) for k in MAP.get(ch,[]))
    t=re.sub(r'\*\*(.*?)\*\*',r'\1',t); t=re.sub(r'\*(.*?)\*',r'\1',t)
    return t

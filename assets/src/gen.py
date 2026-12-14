# Generates the hero and the five-parts diagram for Ambient AI Workers, light and dark.
# Usage: python3 gen.py <out-dir>; then node render.js <out-dir> <png-dir> renders each SVG at 2x.
import html,sys
P={
 'light':dict(bg='#FAFAF7',ink='#1F2430',muted='#5B6270',box='#E8EEF9',boxS='#3B5BA9',rec='#FDF1DC',recS='#B7791F',ok='#E7F6EE',okS='#2F855A',inb='#F1EAFB',inbS='#6B46C1',port='#C53030',panel='#FFFFFF',line='#9AA3B2'),
 'dark':dict(bg='#14171F',ink='#ECEFF4',muted='#A3ABB9',box='#1F2A44',boxS='#7FA2F0',rec='#3A2E17',recS='#F0B95A',ok='#17352A',okS='#68D39C',inb='#2C2142',inbS='#B794F4',port='#FC8181',panel='#1B1F29',line='#5A6375'),
}
F="font-family='Inter, Segoe UI, Helvetica, Arial, sans-serif'"
def t(x,y,s,size,fill,w=400,anchor='middle'):
    return f"<text x='{x}' y='{y}' {F} font-size='{size}' font-weight='{w}' fill='{fill}' text-anchor='{anchor}'>{html.escape(s)}</text>"
def box(x,y,w,h,fill,stroke,r=12,dash=None):
    d=f" stroke-dasharray='{dash}'" if dash else ""
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{fill}' stroke='{stroke}' stroke-width='2.5'{d}/>"
def arrow(x1,y1,x2,y2,c,col=None):
    col=col or c['line']
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{col}' stroke-width='3' marker-end='url(#a{col[1:]})'/>"
def marker(col):
    return f"<marker id='a{col[1:]}' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto'><path d='M0,0 L10,5 L0,10 z' fill='{col}'/></marker>"
def head(W,H,c,cols):
    return [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>","<defs>"+"".join(marker(x) for x in cols)+"</defs>",f"<rect width='100%' height='100%' fill='{c['bg']}'/>"]

def hero(m):
    c=P[m]; W,H=1280,640; o=head(W,H,c,[c['line'],c['port']])
    o.append(t(70,92,"PANAVERSITY · AI-NATIVE FOUNDERS ACADEMY · PART II",17,c['port'],800,'start'))
    o.append(t(70,160,"Build Serverless",52,c['ink'],800,'start'))
    o.append(t(70,224,"Ambient AI Workers",52,c['ink'],800,'start'))
    o.append(t(70,282,"Keep the Worker, Change the Model",28,c['muted'],600,'start'))
    tag=["Standing duties, not prompts.","Quiet on a quiet day.","Asks before it pays or sends.","Switch the model; keep every rule.","Benchmarked against the market's best."]
    for i,s in enumerate(tag): o.append(t(70,340+i*34,s,22,c['ink'],500,'start'))
    o.append(t(70,560,"For Academy graduates · Ledger Desk, made ambient · 16 steps",17,c['muted'],400,'start'))
    o.append(t(70,588,"Pi Durable on Cloudflare · Neon · MCP Apps · two providers · matched benchmarks",15,c['muted'],400,'start'))
    # right: the reference day as a timeline card
    x0,y0,w=690,46,520
    o.append(box(x0,y0,w,404,c['panel'],c['line'],16))
    o.append(t(x0+24,y0+38,"Sunrise Bakery · Wednesday 3 March",18,c['ink'],800,'start'))
    rows=[("07:30","Morning brief in the inbox","quiet",c['okS']),("08:00","Supplier wants paying sooner","alert once",c['inbS']),("08:01","The same email again","ignored",c['okS']),("08:15","Worker restarts","resumed",c['okS']),("08:30","Oven repair drains the account","options redone",c['inbS'])]
    for i,(tm,ev,res,col) in enumerate(rows):
        y=y0+78+i*58
        o.append(f"<circle cx='{x0+34}' cy='{y}' r='7' fill='{col}'/>")
        if i<len(rows)-1: o.append(f"<line x1='{x0+34}' y1='{y+9}' x2='{x0+34}' y2='{y+49}' stroke='{c['line']}' stroke-width='2'/>")
        o.append(t(x0+54,y+6,tm,16,c['muted'],700,'start'))
        o.append(t(x0+112,y+6,ev,16,c['ink'],600,'start'))
        o.append(box(x0+w-142,y-15,122,30,c['bg'],col,15))
        o.append(t(x0+w-81,y+6,res,14,col,700))
    o.append(t(x0+w/2,y0+384,"→ one decision for the owner, with the figures behind it",15,c['muted'],600))
    # model port with two providers
    yp=486
    o.append(f"<line x1='{x0}' y1='{yp}' x2='{x0+w}' y2='{yp}' stroke='{c['port']}' stroke-width='4' stroke-dasharray='14 8'/>")
    o.append(t(x0+w/2,yp-10,"model port",15,c['port'],800))
    for i,(a,b) in enumerate([("Provider A","Workers AI"),("Provider B","through AI Gateway")]):
        x=x0+20+i*270
        o.append(box(x,yp+22,210,58,c['ok'],c['okS'],10))
        o.append(t(x+105,yp+46,a,16,c['ink'],800)); o.append(t(x+105,yp+66,b,13,c['ink'],500))
    o.append(t(x0+245,yp+57,"⇄",26,c['port'],800))
    o.append(t(x0+w/2,yp+108,"switch at a checkpoint · zero bytes to a prohibited provider",14,c['muted'],500))
    o.append("</svg>"); return "\n".join(o)

def diagram(m):
    c=P[m]; W,H=1200,760; o=head(W,H,c,[c['line'],c['port'],c['inbS']])
    o.append(t(W/2,50,"The ambient worker: five parts",30,c['ink'],800))
    o.append(t(W/2,82,"The application keeps the commitments. A model only proposes, and code checks.",18,c['muted']))
    def part(x,y,w,h,title,lines,fill,stroke):
        o.append(box(x,y,w,h,fill,stroke))
        o.append(t(x+w/2,y+30,title,19,c['ink'],800))
        for i,l in enumerate(lines): o.append(t(x+w/2,y+56+i*21,l,14,c['ink'],500))
    # row 1
    part(40,120,220,150,"Sources",["mail · bank feed","calendar · documents","(untrusted text)"],c['panel'],c['line'])
    part(320,120,240,150,"Duties + triggers",["standing duties as data","schedules · events","dedupe before any model"],c['box'],c['boxS'])
    part(620,120,240,150,"Duty run",["Pi Durable worker","options checked by code","authorize before acting"],c['box'],c['boxS'])
    part(920,120,240,150,"The inbox",["one work list per person","MCP App in Claude, ChatGPT","WhatsApp alert + link"],c['inb'],c['inbS'])
    o.append(arrow(262,195,316,195,c)); o.append(arrow(562,195,616,195,c)); o.append(arrow(862,195,916,195,c,c['inbS']))
    o.append(f"<path d='M1040,272 L1040,322 L800,322 L800,284' fill='none' stroke='{c['inbS']}' stroke-width='3' marker-end='url(#a{c['inbS'][1:]})'/>")
    o.append(t(920,350,"the owner: approve · edit · pause",15,c['inbS'],700))
    o.append(t(920,372,"approval bound to the revision she saw",14,c['inbS'],600))
    # record
    o.append(box(40,400,1120,110,c['rec'],c['recS']))
    o.append(t(600,436,"The business record (Neon, row-level security, per customer)",20,c['ink'],800))
    o.append(t(600,466,"duties · event keys · tasks · revisions · drafts · approvals · receipts · corrections · spend",15,c['ink'],500))
    o.append(t(600,490,"reloaded before every run, so a restart or a model switch loses nothing",14,c['muted'],500))
    for x in (440,680,1120): o.append(f"<line x1='{x}' y1='272' x2='{x}' y2='396' stroke='{c['recS']}' stroke-width='2.5' stroke-dasharray='6 6'/>")
    # port
    yp=560
    o.append(f"<line x1='40' y1='{yp}' x2='1160' y2='{yp}' stroke='{c['port']}' stroke-width='4' stroke-dasharray='14 8'/>")
    o.append(t(600,yp-12,"the model port (src/models/): the only code that talks to a model",16,c['port'],800))
    o.append(f"<line x1='1040' y1='512' x2='1040' y2='{yp-2}' stroke='{c['port']}' stroke-width='3'/>")
    provs=[("Provider A","Workers AI",c['ok'],c['okS']),("Provider B","through AI Gateway",c['ok'],c['okS']),("Prohibited","zero bytes, proved by log",c['panel'],c['port'])]
    for i,(a,b,f,s) in enumerate(provs):
        x=140+i*330
        o.append(box(x,yp+40,260,70,f,s,12,'8 6' if i==2 else None))
        o.append(t(x+130,yp+70,a,18,c['ink'],800)); o.append(t(x+130,yp+94,b,14,c['ink'],500))
    o.append(t(600,yp+150,"policy first, capability second, cost last · switch at a checkpoint, with no edit to duties, permissions or approvals",14,c['muted'],500))
    o.append("</svg>"); return "\n".join(o)

out=sys.argv[1]
for m in ('light','dark'):
    open(f"{out}/hero-{m}.svg","w").write(hero(m))
    open(f"{out}/diagram-ambient-worker-{m}.svg","w").write(diagram(m))

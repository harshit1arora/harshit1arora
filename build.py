import os
OUT = os.path.dirname(os.path.abspath(__file__))          # run from the folder where README.md lives
A = f"{OUT}/assets"
os.makedirs(A, exist_ok=True)

FONT = "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
INK, SUB = "#1d1d1f", "#6e6e73"
BG = '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#FFF8E6"/><stop offset="1" stop-color="#FFEBCB"/></linearGradient>'
GR = '<linearGradient id="gr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFC400"/><stop offset=".5" stop-color="#FF9F0A"/><stop offset="1" stop-color="#FF6A00"/></linearGradient>'
SH = '<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#FF9F0A" flood-opacity=".22"/></filter>'

def esc(s): return s.replace("&", "&amp;").replace('"', "&quot;")
def w(name, s):
    open(f"{A}/{name}", "w", encoding="utf-8").write(s)

def fade(delay, dur=".6s", dy=14):
    return (f'<animate attributeName="opacity" from="0" to="1" begin="{delay}s" dur="{dur}" fill="freeze"/>'
            f'<animateTransform attributeName="transform" type="translate" from="0 {dy}" to="0 0" begin="{delay}s" dur="{dur}" fill="freeze"/>')

# ---------- HEADER ----------
def blob(cx, cy, r, col, op, path, dur):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" opacity="{op}" filter="url(#blur)">'
            f'<animateTransform attributeName="transform" type="translate" values="{path}" dur="{dur}s" repeatCount="indefinite"/></circle>')
sparks = ""
for i, (x, y) in enumerate([(120, 60), (900, 90), (240, 250), (780, 40), (560, 280), (60, 170), (950, 230)]):
    sparks += f'<circle cx="{x}" cy="{y}" r="3" fill="#FF9F0A"><animate attributeName="opacity" values="0;1;0" dur="{2.5+i*.4}s" begin="{i*.5}s" repeatCount="indefinite"/></circle>'
w("header.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 330" width="1000" height="330" role="img" aria-label="Harshit Arora, Full Stack Developer, Analytics, AI Builder">
<defs>{BG}{GR}<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="45"/></filter>
<clipPath id="c"><rect width="1000" height="330" rx="32"/></clipPath></defs>
<g clip-path="url(#c)">
<rect width="1000" height="330" fill="url(#bg)"/>
{blob(170,80,130,"#FFD60A",.6,"0 0;70 40;20 -10;0 0",10)}
{blob(830,250,150,"#FF9F0A",.5,"0 0;-80 -30;-20 20;0 0",12)}
{blob(540,40,90,"#FFE066",.7,"0 0;-60 50;40 30;0 0",9)}
{blob(960,30,80,"#FF6A00",.3,"0 0;-40 60;0 0",11)}
{sparks}
</g>
<g>{fade(0.2,"1s",24)}
<text x="500" y="160" text-anchor="middle" font-family="{FONT}" font-size="78" font-weight="700" letter-spacing="-3" fill="{INK}">Harshit <tspan fill="url(#gr)">Arora</tspan></text></g>
<g>{fade(0.7,"1s")}
<text x="500" y="212" text-anchor="middle" font-family="{FONT}" font-size="24" fill="{SUB}">Full Stack Developer  ·  Analytics  ·  AI Builder</text></g>
<g>{fade(1.2,"1s")}
<rect x="372" y="244" width="256" height="42" rx="21" fill="#fff" stroke="#FFD9A0"/>
<circle cx="404" cy="265" r="5" fill="#FF9F0A"><animate attributeName="r" values="5;8;5" dur="1.8s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;.4;1" dur="1.8s" repeatCount="indefinite"/></circle>
<text x="424" y="271" font-family="{FONT}" font-size="16" font-weight="600" fill="{INK}">Open to internships</text></g>
</svg>''')

# ---------- TAGLINE ----------
lines = ["B.Tech CS @ VIT Bhopal · Class of 2027", "Building products, not demos", "MERN · SQL · AI tooling · shipping fast", "Open to SDE & Analytics internships"]
t = ""
n = len(lines)
for i, l in enumerate(lines):
    s, e, f = i / n, (i + 1) / n, .02
    kt = [0, s, s + f, e - f, e, 1]
    kt = [min(1, max(0, round(k, 4))) for k in kt]
    t += (f'<text x="500" y="40" text-anchor="middle" font-family="{FONT}" font-size="26" font-weight="600" fill="{INK}" opacity="{int(i == 0)}">{esc(l)}'
          f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="{";".join(map(str,kt))}" dur="{n*3.5}s" repeatCount="indefinite"/>'
          f'<animateTransform attributeName="transform" type="translate" values="0 10;0 10;0 0;0 0;0 -10;0 -10" keyTimes="{";".join(map(str,kt))}" dur="{n*3.5}s" repeatCount="indefinite"/></text>')
w("tagline.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 64" width="1000" height="64" role="img" aria-label="{esc(" | ".join(lines))}"><rect width="1000" height="64" rx="20" fill="#FFF8E6"/>{t}</svg>')

# ---------- DIVIDER ----------
w("divider.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 24" width="1000" height="24" aria-hidden="true">
<defs><linearGradient id="d" x1="0" x2="1"><stop offset="0" stop-color="#FFC400" stop-opacity="0"/><stop offset=".5" stop-color="#FF9F0A"/><stop offset="1" stop-color="#FF6A00" stop-opacity="0"/></linearGradient></defs>
<rect x="100" y="11" width="800" height="2" rx="1" fill="url(#d)"/>
<circle cy="12" r="5" fill="#FF9F0A"><animate attributeName="cx" values="100;900;100" dur="6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.9;1" dur="6s" repeatCount="indefinite"/></circle></svg>''')

# ---------- TERMINAL ----------  (edit email / portfolio / LinkedIn here)
rows = [("h", "profile"), ("Status", "● Open to internships"), ("Name", "Harshit Arora"), ("Host", "VIT Bhopal (B.Tech CS '27)"),
        ("Role", "Full Stack Developer"), ("Environment", "GitHub, Docker, Figma"), ("Tools", "GCP, AWS, Azure"),
        ("Languages", "Python, C++, Java, JS, SQL"), ("Spoken", "English, Hindi"), ("Focus", "Full Stack, Analytics, AI"),
        ("Interests", "APIs, SQL, Product design"), ("Hobbies", "Hackathons, Building, Shipping"),
        ("h", "contact"), ("GitHub", "@harshit1arora"),
        ("h", "stack"), ("Frontend", "React.js, React Native, Tailwind"), ("Backend", "FastAPI, Django, Flask, Node.js"), ("Data", "PostgreSQL, Redis, MongoDB")]
y0, st = 118, 24
H = y0 + len(rows) * st + 70
r = ""
for i, (k, v) in enumerate(rows):
    y = y0 + i * st
    if k == "h":
        r += f'<g>{fade(.3+i*.12,".5s",8)}<text x="340" y="{y}" font-family="{MONO}" font-size="14" font-weight="700" fill="#FF9F0A">— {v}</text><rect x="{340+14*(len(v)+3)}" y="{y-4}" width="{620-14*(len(v)+3)}" height="1" fill="#FFE2B0"/></g>'
    else:
        vc = "#FF6A00" if k == "Status" else INK
        r += f'<g>{fade(.3+i*.12,".5s",8)}<text x="340" y="{y}" font-family="{MONO}" font-size="14" font-weight="700" fill="#E07B00">{k}</text><text x="470" y="{y}" font-family="{MONO}" font-size="14" fill="{vc}">{esc(v)}</text></g>'
yl = y0 + len(rows) * st + 14
w("terminal.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {H}" width="1000" height="{H}" role="img" aria-label="Profile card for Harshit Arora">
<defs>{BG}{GR}{SH}</defs>
<rect width="1000" height="{H}" rx="32" fill="url(#bg)"/>
<rect x="24" y="24" width="952" height="{H-48}" rx="24" fill="#fff" filter="url(#sh)"/>
<circle cx="56" cy="58" r="7" fill="#FF5F57"/><circle cx="80" cy="58" r="7" fill="#FEBC2E"/><circle cx="104" cy="58" r="7" fill="#28C840"/>
<text x="500" y="63" text-anchor="middle" font-family="{FONT}" font-size="14" fill="{SUB}">harshit@arora — zsh</text>
<rect x="24" y="82" width="952" height="1" fill="#FFEFD2"/>
<g transform="translate(180 {H/2-10})">
<circle r="92" fill="none" stroke="url(#gr)" stroke-width="3" stroke-dasharray="6 12" stroke-linecap="round"><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="24s" repeatCount="indefinite"/></circle>
<circle r="70" fill="url(#gr)"><animate attributeName="r" values="70;74;70" dur="4s" repeatCount="indefinite"/></circle>
<text y="16" text-anchor="middle" font-family="{FONT}" font-size="48" font-weight="700" letter-spacing="-2" fill="#fff">HA</text></g>
<g>{fade(.2,".6s",8)}<text x="340" y="{y0-34}" font-family="{MONO}" font-size="14" fill="#8e8e93">harshit@arora</text></g>
{r}
<text x="340" y="{yl+22}" font-family="{MONO}" font-size="15" font-weight="700" fill="{INK}">$ <tspan fill="#FF9F0A">ship</tspan> --things-that-matter</text>
<rect x="{340+15*.6*29+4}" y="{yl+8}" width="9" height="18" fill="#FF9F0A"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1s" repeatCount="indefinite"/></rect>
</svg>''')

# ---------- STACK ----------
groups = [
    ('Languages', ['Python', 'C++', 'Java', 'JavaScript', 'SQL', 'HTML5', 'CSS3']),
    ('Web & mobile', ['React.js', 'React Native', 'Node.js', 'Express.js']),
    ('Python APIs', ['FastAPI', 'Django', 'Flask', 'REST APIs']),
    ('AI systems', ['LangChain', 'LangGraph', 'LLMs', 'Multi-agent systems', 'RAG']),
    ('AI engineering', ['MCP servers', 'Agent evaluation', 'Sarvam AI']),
    ('ML & vision', ['TensorFlow', 'Keras', 'OpenCV', 'NumPy', 'SciPy', 'Matplotlib']),
    ('Cloud', ['Google Cloud Platform', 'AWS', 'Azure', 'Docker', 'Kubernetes']),
    ('Databases', ['PostgreSQL', 'Redis', 'Firestore', 'Supabase', 'MongoDB']),
    ('Testing & delivery', ['Pytest', 'Postman', 'API testing', 'Test automation', 'Git/GitHub']),
    ('Developer tools', ['GitHub Actions', 'Claude Code', 'ChatGPT Codex']),
    ('Design', ['Figma', 'Adobe XD', 'User-centered design', 'Responsive design']),
    ('Design practice', ['Usability', 'Accessibility']),
    ('Analytics', ['Power BI', 'Data governance', 'Compliance']),
    ('Systems', ['Celery', 'Distributed systems', 'Webhooks']),
    ('Observability', ['Structured logging', 'Observability']),
]
sy, rh = 40, 62
p = ""
k = 0
for gi, (g, items) in enumerate(groups):
    y = sy + gi * rh
    p += f'<text x="48" y="{y+27}" font-family="{FONT}" font-size="17" font-weight="700" fill="{INK}">{esc(g)}</text>'
    x = 230
    for it in items:
        wd = len(it) * 8.6 + 34
        fill, stroke, tc = (("#FFF4C2", "#FFD60A", "#7A5A00") if k % 2 == 0 else ("#FFE4C4", "#FF9F0A", "#8A3F00"))
        p += (f'<g>{fade(.2+k*.08,".5s",10)}<rect x="{x}" y="{y}" width="{wd:.0f}" height="40" rx="20" fill="{fill}" stroke="{stroke}" stroke-opacity=".6"/>'
              f'<text x="{x+wd/2:.0f}" y="{y+26}" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="600" fill="{tc}">{esc(it)}</text></g>')
        x += wd + 12
        k += 1
stack_description = ". ".join(f"{name}: {', '.join(items)}" for name, items in groups)
H2 = sy + len(groups) * rh + 10
w("stack.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {H2}" width="1000" height="{H2}" role="img" aria-label="{esc(stack_description)}">
<defs>{BG}{SH}</defs><rect width="1000" height="{H2}" rx="32" fill="url(#bg)"/>
<rect x="20" y="16" width="960" height="{H2-32}" rx="24" fill="#fff" filter="url(#sh)"/>{p}</svg>''')

# ---------- PROJECTS ----------
projects = [("WalSpectra", "W", ["Scalable full-stack product with", "clean UI and solid API design."], ["MERN", "REST APIs"], 0),
            ("TataBot", "T", ["Chat-based loan and BFSI assistant,", 'a "Loan Buddy" for banking.'], ["LangGraph", "FastMCP"], 1.3),
            ("GuruVaani", "G", ["AI assistant built for teachers", "and classrooms."], ["AI", "Web"], 2.6)]
for i, (nm, ch, d, tags, dl) in enumerate(projects):
    tg, x = "", 36
    for j, tname in enumerate(tags):
        wd = len(tname) * 8 + 28
        c = ("#FFF4C2", "#7A5A00") if j % 2 == 0 else ("#FFE4C4", "#8A3F00")
        tg += f'<rect x="{x}" y="168" width="{wd}" height="30" rx="15" fill="{c[0]}"/><text x="{x+wd/2}" y="188" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="600" fill="{c[1]}">{esc(tname)}</text>'
        x += wd + 8
    w(f"project-{i+1}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 270" width="320" height="270" role="img" aria-label="{nm}: {esc(" ".join(d))}">
<defs>{BG}{GR}{SH}</defs><rect width="320" height="270" rx="28" fill="url(#bg)"/>
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -7;0 0" dur="4s" begin="{dl}s" repeatCount="indefinite"/>
<rect x="16" y="20" width="288" height="226" rx="22" fill="#fff" filter="url(#sh)"/>
<g transform="translate(36 40)"><rect width="52" height="52" rx="14" fill="url(#gr)"/><text x="26" y="36" text-anchor="middle" font-family="{FONT}" font-size="28" font-weight="700" fill="#fff">{ch}</text></g>
<text x="102" y="74" font-family="{FONT}" font-size="26" font-weight="700" letter-spacing="-.5" fill="{INK}">{nm}</text>
<text x="36" y="124" font-family="{FONT}" font-size="14" fill="{SUB}">{esc(d[0])}</text>
<text x="36" y="144" font-family="{FONT}" font-size="14" fill="{SUB}">{esc(d[1])}</text>
{tg}
<text x="36" y="226" font-family="{FONT}" font-size="14" font-weight="600" fill="#FF6A00">View on GitHub →</text></g></svg>''')

# ---------- FOOTER WAVES ----------
def wave(y, amp, col, op, dur, dirn):
    seg = f"q125,{-amp} 250,0 t250,0" + " t250,0" * 7
    to = -500 if dirn else 500
    fr = 0 if dirn else -500
    return (f'<path d="M-500,{y} {seg} V160 H-500 Z" fill="{col}" opacity="{op}"><animateTransform attributeName="transform" type="translate" '
            f'from="{fr} 0" to="{to+fr} 0" dur="{dur}s" repeatCount="indefinite"/></path>')
w("footer.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 160" width="1000" height="160" preserveAspectRatio="none" aria-hidden="true">
{wave(80,34,"#FFD60A",.45,9,True)}{wave(96,30,"#FF9F0A",.5,13,False)}{wave(116,26,"#FF6A00",.55,17,True)}</svg>''')

print("done")

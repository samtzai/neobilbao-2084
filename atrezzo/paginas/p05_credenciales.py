import random
from common import dirnote, logo_orekak, logo_azul, barcode, qr, izar

BARIK = [  # (clave, titular, índice azul, saldo, nº)
 ("jon", "ELORRIAGA, JON", 68, "  412", "D7-4471-0912"),
 ("nerea", "URKIZA, NEREA", 61, "   37", "D7-5520-1180"),
 ("inaki", "ZUBIAUR, IÑAKI", 72, "  158", "D7-3302-7764"),
 ("amaia", "ETXEZARRETA, AMAIA", 84, "  930", "D7-1029-4415"),
 ("miren", "GARATE, MIREN", 77, "   64", "D7-6610-2208"),
]
POS = [(15, 20), (109.4, 20), (15, 86), (109.4, 86), (15, 152), (109.4, 152), (15, 218), (109.4, 218)]

def chip(x, y, w=11, h=8.5, c="#d6b45a"):
    return (f'<svg class="abs" style="left:{x}mm;top:{y}mm" width="{w}mm" height="{h}mm" viewBox="0 0 22 17">'
            f'<rect x=".5" y=".5" width="21" height="16" rx="3" fill="{c}" stroke="#7a6326" stroke-width=".8"/>'
            f'<path d="M0 6h7v5H0M22 6h-7v5h7M7 0v17M15 0v17M7 8.5h8" fill="none" stroke="#7a6326" stroke-width=".8"/></svg>')

def barik(k, nombre, indice, saldo, num, x, y, caducada=False):
    foto = f'<div class="ft" style="background-image:url(img/gris_retrato_{k}.jpg)"></div>' if k else '<div class="ft vacia"></div>'
    extra = ""
    if caducada:
        r = random.Random(7)
        marks = "".join(f'<path d="M{r.uniform(8,80):.1f},{r.uniform(5,50):.1f} q{r.uniform(-3,3):.1f},{r.uniform(2,6):.1f} {r.uniform(-1,1):.1f},{r.uniform(9,16):.1f}" stroke="rgba(255,255,255,.75)" stroke-width=".55" fill="none"/>' for _ in range(14))
        extra = (f'<svg class="abs" style="left:0;top:0" width="85.6mm" height="54mm" viewBox="0 0 85.6 54">{marks}</svg>'
                 '<div class="cad">CADUCADA</div>')
    idx = f'<div class="ix"><small>ÍNDICE AZUL</small><b>{indice}</b></div>' if indice else '<div class="ix neg"><small>ÍNDICE AZUL</small><b>—</b></div>'
    return f'''<div class="cut card barik{" vieja" if caducada else ""}" style="left:{x}mm;top:{y}mm">
<div class="top">{logo_orekak(5.2,"#fff","#00D4F0")}<span>BARIK CORPORATIVA</span><em>MAG-LEV · NB</em></div>
{chip(4.5, 12.5)}{foto}
<div class="dt"><small>TITULAR</small><b>{nombre}</b><small>RESIDENCIA</small><span>Distrito 7 «La Margen»</span>
<small>SALDO</small><span class="mono">{saldo} CR</span></div>{idx}
<div class="num">{num}</div><div class="bc">{barcode(num, 30, 6.2, "#0E1319", False)}</div>{extra}</div>'''

def html():
    cards = ""
    for i, (k, n, ix, s, num) in enumerate(BARIK):
        cards += barik(k, n, ix, s, num, *POS[i])
    x, y = POS[5]
    cards += f'''<div class="cut card gurutzeta" style="left:{x}mm;top:{y}mm">
<div class="band"><span class="cruz">✚</span> DISPENSARIO DE GURUTZETA PERIFÉRICO</div>
<div class="ft" style="background-image:url(img/gris_retrato_inaki.jpg)"></div>
<div class="dt"><small>PERSONAL SANITARIO</small><b>IÑAKI ZUBIAUR</b><span class="rol">CELADOR · TURNO DOBLE</span>
<small>ACCESOS</small><span>Plantas 0–12 · Agudos (planta baja)<br>Farmacia: Neuro-Ciclotox</span></div>
<div class="qrw">{qr("GURUTZETA-CELADOR-ZUBIAUR", 13)}</div><div class="pie">Uso obligatorio y visible · Orekak-Corp Salud</div></div>'''
    x, y = POS[6]
    cards += f'''<div class="cut card cripto" style="left:{x}mm;top:{y}mm">
<div class="top">{logo_orekak(5.2,"#C49E35","#C49E35")}<span>TORRE OREKAK · SEGURIDAD</span></div>
{chip(5, 14, 14, 11, "#C49E35")}<div class="iz">{izar(15,"#C49E35")}</div>
<div class="dt"><small>TITULAR</small><b>JEFE DE SEGURIDAD</b><small>NIVEL DE ACCESO</small><span>B-4 · PROYECTOS ESPECIALES</span>
<small>CLAVE CRIPTOGRÁFICA</small><span class="mono">7F3A·C0D2·19E8·44B1</span></div>
<div class="aviso">SI ENCUENTRA ESTA TARJETA NO LA INTRODUZCA EN NINGÚN LECTOR · DEVUÉLVALA A LA TORRE OREKAK</div></div>'''
    x, y = POS[7]
    cards += barik("", "▓▓▓▓▓▓▓, ▓▓▓▓", 0, " -140", "D7-0884-3391", x, y, caducada=True)
    return f'''
<section class="page cred">
<style>
.cred .card{{box-shadow:inset 0 0 0 .25mm rgba(0,0,0,.25)}}
.cred .barik{{background:linear-gradient(125deg,#0A84FF 0%,#0062c4 46%,#0E1319 100%);color:#fff}}
.cred .barik::after{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.06) 0 .6mm,transparent .6mm 2.4mm);pointer-events:none}}
.cred .barik.vieja{{background:linear-gradient(125deg,#4d6f93 0%,#355069 50%,#1f2730 100%);filter:saturate(.7)}}
.cred .top{{position:absolute;left:4mm;right:4mm;top:3mm;display:flex;align-items:center;gap:1.6mm;font:600 7.2pt "Chakra Petch";letter-spacing:.14em}}
.cred .top em{{margin-left:auto;font:normal 6pt "Share Tech Mono";letter-spacing:.06em;color:#9fe8f5}}
.cred .ft{{position:absolute;left:4.5mm;top:23mm;width:17mm;height:22mm;background:center 15%/cover;border:.4mm solid #fff}}
.cred .ft.vacia{{background:repeating-linear-gradient(45deg,#2a3440 0 1mm,#33404d 1mm 2mm)}}
.cred .dt{{position:absolute;left:25mm;top:11mm;width:40mm;font:7.6pt/1.15 "Barlow Semi Condensed"}}
.cred .dt small{{display:block;font:600 5pt "Chakra Petch";letter-spacing:.16em;opacity:.75;margin-top:1.2mm}}
.cred .dt b{{display:block;font:600 8.6pt "Chakra Petch";letter-spacing:.03em}}
.cred .mono{{font-family:"Share Tech Mono"}}
.cred .ix{{position:absolute;right:4mm;top:11mm;width:16mm;height:16mm;border-radius:50%;border:.6mm solid #fff;background:rgba(255,255,255,.14);
  display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.cred .ix small{{font:600 3.9pt/1 "Chakra Petch";letter-spacing:.06em}}
.cred .ix b{{font:17pt/1 "Bebas Neue"}}
.cred .num{{position:absolute;left:25mm;bottom:3.4mm;font:8.2pt "Share Tech Mono";letter-spacing:.14em}}
.cred .bc{{position:absolute;right:3mm;bottom:9.6mm;background:#fff;padding:.6mm 1mm;border-radius:.6mm;line-height:0}}
.cred .cad{{position:absolute;left:3mm;top:33mm;transform:rotate(-12deg);border:.8mm solid #FF5A5F;color:#FF5A5F;font:15pt/1 "Bebas Neue";letter-spacing:.12em;padding:.4mm 2mm;background:rgba(0,0,0,.25)}}
.cred .gurutzeta{{background:#fff url(img/termico.jpg) center/cover;color:var(--night)}}
.cred .gurutzeta .band{{position:absolute;left:0;right:0;top:0;height:8mm;background:#0f7d63;color:#fff;font:600 6.6pt/8mm "Chakra Petch";letter-spacing:.08em;padding-left:3.6mm}}
.cred .gurutzeta .cruz{{font-family:"DejaVu Sans";margin-right:1mm}}
.cred .gurutzeta .ft{{top:12mm;border-color:#0f7d63}}
.cred .gurutzeta .dt{{top:10.5mm;width:44mm}}
.cred .gurutzeta .rol{{display:inline-block;background:#0f7d63;color:#fff;font:600 6.4pt "Chakra Petch";padding:.3mm 1.4mm;margin-top:.6mm;letter-spacing:.06em}}
.cred .gurutzeta .qrw{{position:absolute;right:3.4mm;top:11mm}}
.cred .gurutzeta .pie{{position:absolute;left:0;right:0;bottom:0;background:#e4efe9;font:6pt/4.2mm "Share Tech Mono";text-align:center;color:#2b5c4f}}
.cred .cripto{{background:radial-gradient(circle at 80% 10%,#2b2f36,#08090b 70%);color:#e9dcb2}}
.cred .cripto .top{{color:#C49E35}}
.cred .cripto .iz{{position:absolute;right:4mm;top:11mm;opacity:.95}}
.cred .cripto .dt{{left:24mm;top:12mm}}
.cred .cripto .aviso{{position:absolute;left:4mm;right:4mm;bottom:2.6mm;font:4.9pt/1.2 "Share Tech Mono";color:#8f835f;letter-spacing:.04em}}
</style>
<div class="lbl" style="left:15mm;top:10mm">BARIK CORPORATIVAS · UNA POR PJ — ANOTA A LÁPIZ LOS CAMBIOS DE SALDO</div>
{cards}
{dirnote(5, "Credenciales", "Barik y pase: al inicio · Tarjeta criptográfica: Escena 2.2 · Barik caducada: botín 1d10 = 1")}
</section>'''

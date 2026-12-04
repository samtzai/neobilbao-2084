import math, random
from common import dirnote, logo_orekak, izar

W, H = 277, 184
INK = "#123a6b"

def t(x, y, s, size=4.2, fam="Chakra Petch", w="600", anchor="start", fill=INK, ls=".4", rot=None):
    tr = f' transform="rotate({rot} {x} {y})"' if rot else ""
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{size}" letter-spacing="{ls}" text-anchor="{anchor}" fill="{fill}"{tr}>{s}</text>'

def html():
    g = '<defs><pattern id="gr" width="5" height="5" patternUnits="userSpaceOnUse"><path d="M5,0H0V5" fill="none" stroke="#a9c3d6" stroke-width=".15"/></pattern>'
    g += f'<pattern id="mu" width="1.6" height="1.6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="1.6" stroke="{INK}" stroke-width=".35"/></pattern>'
    g += '<pattern id="cor" width="3" height="3" patternUnits="userSpaceOnUse"><rect width="3" height="3" fill="#dfe8ee"/><rect width="1.5" height="1.5" fill="#9fb3c4"/><rect x="1.5" y="1.5" width="1.5" height="1.5" fill="#9fb3c4"/></pattern></defs>'
    g += f'<rect width="{W}" height="{H}" fill="url(#gr)"/>'
    # muros exteriores (gruesos, hatched)
    g += f'<path d="M14,64 H96 V40 H262 V170 H96 V122 H14Z" fill="url(#mu)" stroke="{INK}" stroke-width=".9"/>'
    g += f'<path d="M18,68 H100 V44 H258 V166 H100 V118 H18Z" fill="#f4f8fa" stroke="{INK}" stroke-width=".6"/>'
    # ascensor
    g += f'<rect x="22" y="76" width="22" height="34" fill="#fff" stroke="{INK}" stroke-width=".8"/><path d="M22,76 L44,110 M44,76 L22,110" stroke="{INK}" stroke-width=".35"/>'
    g += t(33, 72, "ASCENSOR", 4.4, anchor="middle") + t(33, 116, "ALTA VELOCIDAD", 3.2, anchor="middle", w="500")
    # escáner de retina
    g += f'<g transform="translate(50,82)"><rect x="-3" y="-3" width="6" height="6" fill="#fff" stroke="{INK}" stroke-width=".5"/><circle r="1.7" fill="none" stroke="{INK}" stroke-width=".5"/><circle r=".6" fill="{INK}"/></g>'
    g += t(47, 79.4, "ESCÁNER DE RETINA", 3.2) 
    # control de guardia
    g += f'<rect x="58" y="92" width="30" height="20" fill="#fff" stroke="{INK}" stroke-width=".7"/>' + t(73, 101, "CONTROL", 4, anchor="middle") + t(73, 106, "OFICIAL DE GUARDIA", 2.5, ls=".1", anchor="middle", w="500")
    # pasillo
    g += f'<rect x="44" y="84" width="60" height="6" fill="url(#cor)" stroke="{INK}" stroke-width=".3"/>'
    # puertas acorazadas
    for dy in (-1, 1):
        g += f'<rect x="102" y="{87+dy*0.2 - (5 if dy<0 else -0.4)}" width="4" height="4.6" fill="{INK}"/>'
    g += t(104, 98, "PUERTAS", 3.2, anchor="middle") + t(104, 102, "ACORAZADAS", 3.2, anchor="middle")
    # sala abovedada
    cx, cy, R = 168, 104, 50
    g += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#fff" stroke="{INK}" stroke-width="1.1"/><circle cx="{cx}" cy="{cy}" r="{R-3}" fill="none" stroke="{INK}" stroke-width=".25" stroke-dasharray="1.2 1"/>'
    g += f'<path d="M106,87 H{cx-R+1}" stroke="{INK}" stroke-width=".4"/>'
    for k in range(16):
        a = k * 2 * math.pi / 16 - math.pi / 2
        x, y = cx + 33 * math.cos(a), cy + 33 * math.sin(a)
        g += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" fill="#e9f3f8" stroke="{INK}" stroke-width=".55"/>'
        g += f'<line x1="{cx + 6*math.cos(a):.1f}" y1="{cy + 6*math.sin(a):.1f}" x2="{cx + 29.4*math.cos(a):.1f}" y2="{cy + 29.4*math.sin(a):.1f}" stroke="{INK}" stroke-width=".22" stroke-dasharray=".8 .6"/>'
        g += t(f"{cx + 40.4*math.cos(a):.1f}", f"{cy + 40.4*math.sin(a) + 1.1:.1f}", f"{k+1:02d}", 2.8, "Share Tech Mono", "400", "middle")
    g += f'<circle cx="{cx}" cy="{cy}" r="6" fill="{INK}"/>' + t(cx, cy + 1.3, "NÚCLEO", 2.1, anchor="middle", fill="#fff")
    # pasarela de control
    g += f'<path d="M{cx-26},{cy-44} A50,50 0 0,1 {cx+26},{cy-44}" fill="none" stroke="{INK}" stroke-width="2.4" opacity=".35"/>'
    g += t(cx, cy - R - 1.6, "PASARELA DE CONTROL", 3.2, anchor="middle")
    g += t(254, 162, "SALA ABOVEDADA · 30 m · 16 CÁMARAS", 3.0, anchor="end")
    # rack bus sinaptico
    g += f'<rect x="228" y="50" width="26" height="30" fill="#fff" stroke="{INK}" stroke-width=".7"/>'
    for k in range(5):
        g += f'<rect x="{231+k*4.6}" y="54" width="3" height="22" fill="none" stroke="{INK}" stroke-width=".4"/>'
    g += t(241, 86, "BUS SINÁPTICO", 3.8, anchor="middle") + t(241, 90.4, "rack central", 3, anchor="middle", w="500")
    g += f'<path d="M{cx+R-2},{cy-14} C215,84 222,72 228,66" fill="none" stroke="{INK}" stroke-width=".5" stroke-dasharray="1.6 1"/>'
    # valvulas N2
    g += f'<rect x="228" y="116" width="26" height="30" fill="#fff" stroke="{INK}" stroke-width=".7"/>'
    for (vx, vy) in [(235, 124), (247, 124), (235, 137), (247, 137)]:
        g += f'<circle cx="{vx}" cy="{vy}" r="3.8" fill="none" stroke="{INK}" stroke-width=".55"/><path d="M{vx-3.8},{vy} H{vx+3.8} M{vx},{vy-3.8} V{vy+3.8}" stroke="{INK}" stroke-width=".35"/>'
    g += t(241, 152, "VÁLVULAS N₂", 3.8, anchor="middle") + t(241, 156.4, "volantes manuales", 3, anchor="middle", w="500")
    g += f'<path d="M{cx+R-2},{cy+14} C215,124 222,130 228,132" fill="none" stroke="{INK}" stroke-width=".5" stroke-dasharray="1.6 1"/>'
    # drenaje / desacoplo
    g += f'<rect x="113" y="158" width="50" height="8" fill="#fff" stroke="{INK}" stroke-width=".6"/>' + t(138, 163.6, "DESACOPLO · DRENAJE", 3.4, anchor="middle")
    g += f'<path d="M138,166 V176 H8" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="3 1.6"/><path d="M8,173 L3,176 L8,179Z" fill="{INK}"/>'
    g += t(60, 181.6, "TÚNELES DE DRENAJE → COLECTOR", 3.4)
    # datos corruptos (huecos del volcado)
    r = random.Random(84)
    for (x, y, w, h) in [(196, 44, 30, 9), (102, 140, 26, 10), (60, 122, 26, 9)]:
        g += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#123a6b" opacity=".88"/>'
        for k in range(int(w // 2)):
            g += f'<rect x="{x+k*2+.3}" y="{y + r.uniform(0,h-2):.1f}" width="1.2" height="{r.uniform(.6,2):.1f}" fill="#7fd7ff" opacity=".8"/>'
        g += t(x + w / 2, y + h / 2 + 1, "DATOS CORRUPTOS", 2.1, "Share Tech Mono", "400", "middle", "#bfe9ff")
    # corte vertical de la torre (inset)
    ox, oy = 14, 14
    g += f'<rect x="{ox}" y="{oy}" width="70" height="40" fill="#fff" stroke="{INK}" stroke-width=".5"/>'
    g += t(ox + 3, oy + 5, "SECCIÓN · TORRE OREKAK", 3.4)
    niveles = [("ÁTICO", 10), ("VESTÍBULO · 0", 19), ("-1", 25), ("-2", 29), ("-3", 33), ("-4", 37)]
    for (n, yy) in niveles:
        g += f'<line x1="{ox+30}" x2="{ox+66}" y1="{oy+yy}" y2="{oy+yy}" stroke="{INK}" stroke-width="{".9" if n=="-4" else ".35"}"/>'
        g += t(ox + 28, oy + yy + 1, n, 2.8, anchor="end", w="600" if n == "-4" else "500")
    g += f'<path d="M{ox+38},{oy+8} V{oy+37}" stroke="{INK}" stroke-width="1.4" stroke-dasharray="1 .8"/>'
    g += f'<rect x="{ox+50}" y="{oy+33}" width="14" height="4" fill="{INK}"/>' + t(ox + 40.4, oy + 15, "ascensor", 2.4, w="500")
    # norte y escala
    g += f'<g transform="translate(250,24)"><circle r="6" fill="#fff" stroke="{INK}" stroke-width=".5"/><path d="M0,-5 L2,1.6 L0,.4 L-2,1.6Z" fill="{INK}"/><text y="-7.4" text-anchor="middle" font-family="Bebas Neue" font-size="4.4" fill="{INK}">N</text></g>'
    # nota a lápiz
    g += t(200, 32, "−4 = cimientos, no la cúspide", 4.6, "Kalam", "400", fill="#8a2a2a", rot=-3, ls="0")
    return f'''
<section class="page land bunker">
<style>
.bunker .hoja{{left:10mm;top:9mm;width:277mm;height:184mm;background:#fff url(img/whiteprint.jpg) center/cover;overflow:hidden}}
.bunker svg{{position:absolute;left:0;top:0}}
.bunker .cart{{position:absolute;left:5mm;bottom:13mm;width:78mm;border:.5mm solid {INK};background:rgba(255,255,255,.9);color:{INK};font:600 5.6pt/1.35 "Chakra Petch";letter-spacing:.08em}}
.bunker .cart div{{padding:1mm 2mm;border-top:.25mm solid {INK}}}
.bunker .cart div:first-child{{border:0;display:flex;gap:2mm;align-items:center}}
.bunker .cart b{{font:15pt/.95 "Bebas Neue";letter-spacing:.04em}}
.bunker .cart .row{{display:flex;justify-content:space-between}}
</style>
<div class="cut hoja">
<svg width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">{g}</svg>
<div class="cart"><div><span style="flex:none;width:9mm;display:flex;justify-content:center">{izar(8, INK)}</span><div>OREKAK-CORP · DIV. PROYECTOS ESPECIALES IZAR<br><b>NIVEL -4 · PLANO DE ACCESO</b></div></div>
<div class="row"><span>PROYECTO IZAR</span><span>REV. 3</span></div>
<div class="row"><span>RECONSTRUCCIÓN PARCIAL · VOLCADO NEURAL</span><span>PA-84-041</span></div>
<div class="row"><span>ACCESO: TARJETA JEFE DE SEGURIDAD + RETINA</span><span>CONFIDENCIAL</span></div></div>
</div>
{dirnote(10, "Plano de acceso al Búnker -4 (apaisado)", "Escena 2.2, cuando Albéniz descodifica el puerto de Ane")}
</section>'''

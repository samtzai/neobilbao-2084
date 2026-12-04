import random, math
from common import dirnote, logo_orekak, wobble

W, H = 277, 182

def bloques(seed, x0, y0, x1, y1, avoid):
    r = random.Random(seed); out = ""
    y = y0
    while y < y1:
        x = x0
        h = r.uniform(6, 10)
        while x < x1:
            w = r.uniform(5, 11)
            cx, cy = x + w / 2, y + h / 2
            if not any(ax0 < cx < ax1 and ay0 < cy < ay1 for ax0, ay0, ax1, ay1 in avoid):
                out += f'<rect x="{x:.1f}" y="{y:.1f}" width="{w-1.4:.1f}" height="{h-1.4:.1f}" class="bq"/>'
            x += w
        y += h
    return out

def pin(n, x, y, c="#FF2D78"):
    return (f'<g transform="translate({x},{y})"><path d="M0,0 C-4,-5 -4.6,-7 -4.6,-9 A4.6,4.6 0 1,1 4.6,-9 C4.6,-7 4,-5 0,0Z" fill="{c}" stroke="#0E1319" stroke-width=".5"/>'
            f'<text x="0" y="-7.4" text-anchor="middle" font-family="Bebas Neue" font-size="6.6" fill="#fff">{n}</text></g>')

def html():
    avoid = [(0, 62, 277, 93), (150, 0, 277, 62), (0, 140, 277, 182), (38, 94, 84, 130), (160, 96, 268, 134), (93, 16, 132, 47), (0, 0, 96, 30), (4, 116, 62, 142), (82, 94, 160, 106)]
    g = '<defs><pattern id="hatch" width="2" height="2" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="2" stroke="#7d97a3" stroke-width=".5"/></pattern>'
    g += '<pattern id="grid" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M10,0H0V10" fill="none" stroke="#9fd8e4" stroke-width=".18"/></pattern></defs>'
    g += f'<rect width="{W}" height="{H}" fill="url(#grid)"/>'
    # Vieja Ría
    g += '<path d="M0,150 C40,142 70,158 110,152 C150,146 175,160 215,150 C240,144 260,150 277,146 L277,182 L0,182Z" fill="#cfe1e6" stroke="#0E1319" stroke-width=".6"/>'
    g += '<path d="M0,150 C40,142 70,158 110,152 C150,146 175,160 215,150 C240,144 260,150 277,146 L277,182 L0,182Z" fill="url(#hatch)" opacity=".5"/>'
    g += '<text x="226" y="166" text-anchor="middle" font-family="Chakra Petch" font-weight="600" font-size="6" letter-spacing="1.2" fill="#355a66">VIEJA RÍA</text><text x="226" y="172" text-anchor="middle" font-family="Barlow Semi Condensed" font-size="4.2" fill="#355a66">dársenas industriales</text>'
    # bloques colmena
    g += bloques(5, 4, 4, 150, 68, avoid) + bloques(9, 4, 94, 277, 140, avoid)
    # Cúpula Dorada y Torre Orekak
    g += '<path d="M168,58 A62,52 0 0,1 277,30" fill="none" stroke="#C49E35" stroke-width="1.4" stroke-dasharray="4 2.4"/>'
    g += '<path d="M178,58 A52,44 0 0,1 277,38" fill="none" stroke="#C49E35" stroke-width=".5" stroke-dasharray="1 1.6"/>'
    g += '<rect x="226" y="10" width="14" height="48" fill="#0E1319"/><rect x="229" y="4" width="8" height="8" fill="#0E1319"/>'
    for k in range(9):
        g += f'<rect x="228.5" y="{13+k*5}" width="9" height="1.4" fill="#00D4F0" opacity=".8"/>'
    g += '<text x="222" y="22" text-anchor="end" font-family="Bebas Neue" font-size="8" fill="#0E1319">TORRE OREKAK</text>'
    g += '<text x="222" y="28" text-anchor="end" font-family="Barlow Semi Condensed" font-size="4.2" fill="#4B5358">acceso solo con autorización</text>'
    g += '<text x="176" y="50" font-family="Chakra Petch" font-weight="600" font-size="4" letter-spacing=".5" fill="#8a6d1f" transform="rotate(-16 176 50)">CÚPULA DORADA · EN OBRAS</text>'
    # Mag-lev Línea 4 (viaducto)
    g += '<path d="M0,80 C60,74 110,86 160,80 S240,74 277,82" fill="none" stroke="#0E1319" stroke-width="5.4"/>'
    g += '<path d="M0,80 C60,74 110,86 160,80 S240,74 277,82" fill="none" stroke="#FF2D78" stroke-width="2.2"/>'
    g += '<path d="M0,80 C60,74 110,86 160,80 S240,74 277,82" fill="none" stroke="#fff" stroke-width=".5" stroke-dasharray="2 2"/>'
    g += '<text x="8" y="70" font-family="Chakra Petch" font-weight="bold" font-size="4.3" letter-spacing=".5" fill="#C2185B">MAG-LEV · LÍNEA 4 · UN CONVOY CADA 6 MIN</text>'
    g += '<text x="270" y="92" text-anchor="end" font-family="Barlow Semi Condensed" font-size="4.2" fill="#4B5358">→ fábricas periféricas</text>'
    # Estación
    g += '<rect x="109" y="72" width="40" height="16" rx="2" fill="#fff" stroke="#0E1319" stroke-width=".8"/>'
    g += '<text x="129" y="81.6" text-anchor="middle" font-family="Bebas Neue" font-size="6" fill="#0E1319">ESTACIÓN CENTRAL D7</text>'
    for k in range(6):
        g += f'<rect x="{114.5+k*5}" y="84" width="3" height="2.4" fill="#0A84FF"/>'
    # Tasca Zulo, bajo el viaducto
    g += '<rect x="64" y="83" width="16" height="9" fill="#0E1319"/><text x="72" y="89.4" text-anchor="middle" font-family="Bebas Neue" font-size="5.4" fill="#FFB547">ZULO</text>'
    g += f'<path d="{wobble([(60,96),(58,88),(64,79),(76,78),(84,84),(84,94),(72,98),(60,96)],0.5,3)}" fill="none" stroke="#1d3f9e" stroke-width=".7"/>'
    g += '<text x="86" y="101" font-family="Kalam" font-size="5" fill="#1d3f9e">aquí nos vemos · J.A. no pregunta</text>'
    # Gurutzeta
    g += '<rect x="46" y="100" width="26" height="20" fill="#e8f3ee" stroke="#0E1319" stroke-width=".8"/>'
    for k in range(4):
        g += f'<line x1="46" x2="72" y1="{104+k*4}" y2="{104+k*4}" stroke="#9cc5b5" stroke-width=".4"/>'
    g += '<text x="59" y="112" text-anchor="middle" font-family="DejaVu Sans" font-size="9" fill="#0f7d63">✚</text>'
    g += '<text x="59" y="125.6" text-anchor="middle" font-family="Bebas Neue" font-size="5.6" fill="#0E1319">DISPENSARIO GURUTZETA</text>'
    # Kutxa
    g += '<rect x="99" y="24" width="28" height="18" fill="#fff" stroke="#0E1319" stroke-width=".8"/>'
    g += '<path d="M101,40 l4,-6 l4,6 l4,-6 l4,6 l4,-6 l4,6" fill="none" stroke="#10B981" stroke-width=".7"/>'
    g += '<text x="113" y="31" text-anchor="middle" font-family="Bebas Neue" font-size="6" fill="#0E1319">GAZTETXE «KUTXA»</text>'
    # Bocas del Colector
    for (bx, by) in [(196, 112), (212, 120), (226, 112)]:
        g += f'<circle cx="{bx}" cy="{by}" r="4" fill="#fff" stroke="#0E1319" stroke-width=".8"/>'
        for d in (-2, 0, 2):
            g += f'<line x1="{bx+d}" y1="{by-3.4}" x2="{bx+d}" y2="{by+3.4}" stroke="#0E1319" stroke-width=".5"/>'
    g += '<path d="M212,124 C214,132 216,140 222,149" fill="none" stroke="#4A7C2A" stroke-width="1.4" stroke-dasharray="2 1.4"/>'
    g += '<text x="189" y="117" text-anchor="end" font-family="Bebas Neue" font-size="6" fill="#0E1319">BOCAS DEL COLECTOR</text>'
    g += '<text x="236" y="125" font-family="Barlow Semi Condensed" font-size="4" fill="#4A7C2A">☣ peligro biológico</text>'
    # pins
    g += pin(1, 72, 82) + pin(2, 129, 72) + pin(3, 59, 100) + pin(4, 113, 24) + pin(5, 212, 112) + pin(6, 248, 30, "#0A84FF")
    # Norte y escala
    g += '<g transform="translate(14,128)"><circle r="7" fill="#fff" stroke="#0E1319" stroke-width=".6"/><path d="M0,-6 L2.4,2 L0,.6 L-2.4,2Z" fill="#0E1319"/><text y="-8.4" text-anchor="middle" font-family="Bebas Neue" font-size="5" fill="#0E1319">N</text></g>'
    g += '<g transform="translate(26,134)"><rect width="10" height="1.6" fill="#0E1319"/><rect x="10" width="10" height="1.6" fill="#fff" stroke="#0E1319" stroke-width=".3"/><rect x="20" width="10" height="1.6" fill="#0E1319"/><text x="0" y="5.6" font-family="Share Tech Mono" font-size="3.6">0</text><text x="30" y="5.6" text-anchor="end" font-family="Share Tech Mono" font-size="3.6">300 m</text></g>'
    leyenda = [
        ("1", "Tasca «Zulo»", "De Jon Ander, bajo el viaducto de la Línea 4. Cerveza sintética, kalimotxo fosforescente."),
        ("2", "Estación Mag-Lev Central (D7)", "Tornos biométricos que leen tu Barik y calculan tu Índice Azul."),
        ("3", "Dispensario de Gurutzeta Periférico", "Doce plantas. Agudos en la planta baja."),
        ("4", "Gaztetxe digital «Kutxa»", "Antiguo taller de bobinado eléctrico, okupado."),
        ("5", "Bocas del Colector", "Canales de 3 m hacia la Vieja Ría. Rejas oxidadas."),
        ("6", "Torre Orekak", "Bajo la primera cubierta de la Cúpula Dorada."),
    ]
    ley = "".join(f'<div class="it"><span class="n{" az" if n=="6" else ""}">{n}</span><div><b>{t}</b>{d}</div></div>' for n, t, d in leyenda)
    return f'''
<section class="page land mapa">
<style>
.mapa .hoja{{left:10mm;top:9mm;width:277mm;height:184mm;background:#fff url(img/dossier.jpg) center/cover;overflow:hidden}}
.mapa svg.m{{position:absolute;left:0;top:0}}
.mapa .bq{{fill:#e9eef0;stroke:#2b333a;stroke-width:.25}}
.mapa .tit{{position:absolute;left:5mm;top:5mm;background:#fff;border:.6mm solid var(--night);padding:2mm 3mm;width:84mm}}
.mapa .tit h2{{margin:0;font:20pt/.9 "Bebas Neue";color:var(--night)}}
.mapa .tit div{{font:600 6.4pt "Chakra Petch";letter-spacing:.14em;color:var(--cyanosc);display:flex;align-items:center;gap:1.4mm;margin-bottom:.8mm}}
.mapa .ley{{position:absolute;left:4mm;bottom:4mm;width:178mm;background:rgba(255,255,255,.95);border:.5mm solid var(--night);padding:2mm 2.6mm}}
.mapa .ley h3{{margin:0 0 1mm;font:600 7pt "Chakra Petch";letter-spacing:.16em;color:var(--magosc)}}
.mapa .ley .g{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:0 3mm}}
.mapa .it{{display:flex;gap:1.8mm;margin-bottom:1.1mm;font:7.2pt/1.2 "Barlow Semi Condensed"}}
.mapa .it b{{display:block;font:600 7.6pt "Chakra Petch"}}
.mapa .it .n{{flex:none;width:4.6mm;height:4.6mm;border-radius:50%;background:var(--magenta);color:#fff;font:9pt/4.8mm "Bebas Neue";text-align:center}}
.mapa .it .n.az{{background:var(--azul)}}
</style>
<div class="cut hoja">
<svg class="m" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">{g}</svg>
<div class="tit"><div>{logo_orekak(4.4)} OREKAK-CORP · URBANISMO · 2084</div><h2>DISTRITO 7 · «LA MARGEN»</h2></div>
<div class="ley"><h3>PUNTOS DE INTERÉS</h3><div class="g">{ley}</div></div>
</div>
{dirnote(6, "Mapa táctico de La Margen (apaisado)", "Sobre la mesa desde la Escena 1.1 · sin spoilers")}
</section>'''

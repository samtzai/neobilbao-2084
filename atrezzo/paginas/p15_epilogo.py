from common import dirnote, logo_orekak, logo_azul, wobble

def html():
    garabatos = wobble([(10, 30), (60, 26), (40, 40), (80, 36)], 1.2, 7)
    return f'''
<section class="page epi">
<style>
.epi .fol{{left:12mm;top:12mm;width:88mm;height:132mm;background:#fff;border-radius:1mm;overflow:hidden;transform:rotate(0deg)}}
.epi .fol .ph{{position:absolute;left:0;top:0;width:100%;height:84mm;background:url(img/folleto_ejecutiva.jpg) center 20%/cover}}
.epi .fol .band{{position:absolute;left:0;right:0;top:78mm;background:var(--azul);color:#fff;padding:2.6mm 4mm 2.4mm}}
.epi .fol .band small{{font:600 6pt "Chakra Petch";letter-spacing:.2em;display:flex;align-items:center;gap:1.6mm}}
.epi .fol .band b{{display:block;font:22pt/.92 "Bebas Neue";letter-spacing:.02em;margin-top:1mm}}
.epi .fol .tx{{position:absolute;left:4mm;right:4mm;top:110mm;font:8.6pt/1.3 "Barlow Semi Condensed";color:#233}}
.epi .fol .rojo{{position:absolute;left:3mm;top:46mm;font:16pt/1.3 "Rock Salt";color:#c4141c;transform:rotate(-12deg);text-shadow:0 0 .2mm #c4141c,0 0 1.4mm rgba(255,255,255,.9);opacity:.96}}
.epi .fol svg.x{{position:absolute;left:0;top:0}}
.epi .fol .arr{{position:absolute;inset:0;background:linear-gradient(115deg,transparent 46%,rgba(0,0,0,.07) 47%,transparent 49%),linear-gradient(30deg,transparent 60%,rgba(0,0,0,.06) 61%,transparent 63%)}}
.epi .acta{{left:108mm;top:12mm;width:90mm;height:132mm;background:#fff url(img/dossier.jpg) center/cover;padding:7mm 7mm}}
.epi .acta .h{{display:flex;align-items:center;gap:2mm;border-bottom:.5mm solid var(--night);padding-bottom:2mm;font:600 6pt/1.3 "Chakra Petch";letter-spacing:.14em;color:var(--suave)}}
.epi .acta h3{{margin:3mm 0 3mm;font:18pt/.95 "Bebas Neue";color:var(--night)}}
.epi .acta p{{font:9.3pt/1.42 "Special Elite";color:#1d1d1d;margin:0 0 2.4mm}}
.epi .acta .res{{position:absolute;right:6mm;top:22mm;border:.7mm solid #c4252f;color:#c4252f;font:13pt/1 "Bebas Neue";letter-spacing:.12em;padding:.8mm 2mm;transform:rotate(8deg);opacity:.85}}
.epi .acta .pie{{position:absolute;left:7mm;right:7mm;bottom:5mm;font:600 5.6pt "Chakra Petch";letter-spacing:.12em;color:var(--suave);border-top:.25mm solid #9aa;padding-top:1.4mm}}
.epi .cas{{left:12mm;top:156mm;width:92mm;height:60mm;background:linear-gradient(#2a2f35,#14181c);border-radius:3mm}}
.epi .cas .lab{{position:absolute;left:6mm;right:6mm;top:5mm;height:26mm;background:#f6f2e6;border-radius:1.4mm;padding:2mm 3mm;box-sizing:border-box}}
.epi .cas .lab small{{font:600 5.4pt "Chakra Petch";letter-spacing:.2em;color:#777}}
.epi .cas .lab i{{display:block;border-bottom:.3mm solid #b8b2a2;height:5.4mm}}
.epi .cas .win{{position:absolute;left:22mm;right:22mm;top:36mm;height:13mm;background:#0b0d10;border-radius:6.5mm;box-shadow:inset 0 0 0 .5mm #555}}
.epi .cas .win::before,.epi .cas .win::after{{content:"";position:absolute;top:1.5mm;width:10mm;height:10mm;border-radius:50%;background:radial-gradient(circle,#ddd 0 1.2mm,#3a2a20 1.3mm 4.4mm,#222 4.5mm)}}
.epi .cas .win::before{{left:2mm}} .epi .cas .win::after{{right:2mm}}
.epi .cas .mk{{position:absolute;left:6mm;bottom:3mm;font:600 5.6pt "Chakra Petch";letter-spacing:.2em;color:#8b949b}}
.epi .tag2{{left:112mm;top:156mm;width:86mm;height:60mm;background:#fff;border:.5mm solid var(--night);border-radius:2mm;padding:4mm 5mm;box-sizing:border-box}}
.epi .tag2 h4{{margin:0 0 2mm;font:14pt/1 "Bebas Neue";color:var(--night)}}
.epi .tag2 .l{{font:600 6pt "Chakra Petch";letter-spacing:.12em;color:var(--suave);margin-top:2.6mm}}
.epi .tag2 i{{display:block;border-bottom:.3mm solid #b8b2a2;height:5.6mm}}
.epi .jc{{left:12mm;top:228mm;width:186mm;height:30mm;background:#fff;border:.4mm solid var(--night);display:flex}}
.epi .jc div{{border-right:.25mm dashed #aaa;padding:2.4mm 3mm;box-sizing:border-box;font:600 5.8pt "Chakra Petch";letter-spacing:.14em;color:var(--suave)}}
.epi .jc div:last-child{{border:0;flex:1}}
.epi .jc i{{display:block;border-bottom:.3mm solid #c2bdb0;height:5mm}}
</style>
<div class="cut fol"><div class="ph"></div>
<div class="band"><small>{logo_azul(4.6, "#fff")} OREKAK-CORP · PROGRAMA AZUL</small><b>TU NUEVO HOGAR<br>BAJO LA CÚPULA</b></div>
<div class="tx">Pisos luminosos, aire filtrado y un futuro para tu familia. El talento tiene su recompensa.<br><span style="font-size:6.8pt;color:#667">Inscripción gratuita en tu dispensario. Plazas limitadas. Índice Azul mínimo exigido.</span></div>
<svg class="x" width="88mm" height="84mm" viewBox="0 0 88 84"><path d="M8,14 L80,70 M80,12 L10,72" stroke="#c4141c" stroke-width="1" opacity=".7" fill="none"/></svg>
<div class="rojo">No son pisos<br>&nbsp;&nbsp;son féretros</div><div class="arr"></div></div>
<div class="cut acta"><div class="h">{logo_orekak(6)} DIRECTORIO DE OREKAK-CORP · SALA ACORAZADA · CÚPULA DORADA</div>
<div class="res">RESERVADO</div>
<h3>ACTA RESERVADA<br>DICIEMBRE DE 2084</h3>
<p>«El informe de autopsia es inequívoco, señores directores. El cerebro adulto es un callejón sin salida. Posee demasiada biografía, demasiados apegos, demasiada resistencia biológica al mandato colectivo. No toleran el bus de datos.</p>
<p>Si queremos que el sistema operativo de NeoBilbao funcione, necesitamos un sustrato biológico virgen. Mentes que no hayan conocido el mundo exterior. Mentes con una neuroplasticidad maleable, capaces de aceptar una simulación de paraíso sin cuestionar el cable que llevan en la nuca.</p>
<p>Para la próxima generación... no reclutaremos adultos. Nos quedaremos con sus hijos, antes de que dejen de ser niños.»</p>
<div class="pie">COPIA ÚNICA · NO DIGITALIZAR · DESTRUIR TRAS SU LECTURA</div></div>
<div class="cut cas"><div class="lab"><small>MICROCINTA · CARA A · ESCRIBID LA ETIQUETA</small><i></i><i></i><i></i></div><div class="win"></div><div class="mk">MC-60 · CROMO</div></div>
<div class="cut tag2"><h4>DETRÁS DEL MOSTRADOR DEL ZULO</h4>
<div class="l">LO QUE DEJA LA CUADRILLA JUNTO A LA CINTA</div><i></i>
<div class="l">DE QUIÉN ERA</div><i></i>
<div class="l">FECHA</div><i></i></div>
<div class="cut jc"><div style="width:44mm">CARÁTULA · LOMO<i></i><i></i></div><div>CONTENIDO DE LA GRABACIÓN (LO QUE QUERÁIS QUE SE SEPA EN 2102)<i></i><i></i><i></i></div></div>
<div class="lbl" style="left:12mm;top:264mm;width:186mm;line-height:1.5">Folleto: botín n.º 6, en grande. El acta y la cinta, solo en el epílogo. Guardad la cinta y la ficha del Zulo: en «Etxearen Zina» (2102) reaparecen.</div>
{dirnote(15, "Folleto tachado · acta del Directorio · microcinta", "Folleto: botín 6 · Acta y cinta: epílogo, tras la Fase 4")}
</section>'''

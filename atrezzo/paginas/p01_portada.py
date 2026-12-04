from common import dirnote, logo_orekak, izar

FILAS = [
 ("02", "Cartel del Programa Azul (Ane Garate, ganadora)", "Ambiente desde el inicio: pegado en la pared de la Tasca «Zulo». Es la versión oficial; no revela nada.", "Libre"),
 ("03", "Boletín NB·Red de junio + comunicado urgente de Orekak-Corp", "Boletín: antes de la Escena 1.1 (la noticia de hace seis meses). Comunicado: epílogo, solo si en la Fase 4 se divulgó la verdad (Opción A).", "Inicio · epílogo"),
 ("04", "5 tarjetas de secreto + foto de Ane (para Miren)", "Antes de empezar, <b>en privado</b>, a cada jugador la suya. La foto de Ane va con Miren Garate (<i>Retrato en el Bolsillo</i>).", "Secretos"),
 ("05", "Credenciales: 5 Barik, pase de Gurutzeta, tarjeta criptográfica, Barik caducada", "Barik y pase: al inicio. Tarjeta criptográfica del jefe de seguridad: Escena 2.2 (Albéniz). Barik caducada: botín 1d10 = 1.", "Inicio · Fase 2"),
 ("06", "Mapa táctico de La Margen · Distrito 7", "Sobre la mesa desde la Escena 1.1. Sin búnker ni Descartados: solo lo que sabe cualquier vecino.", "Libre"),
 ("07", "Tickets térmicos de 2084 (Zulo, oxígeno, bono, mag-lev, Neuro-Ciclotox)", "Zulo y mag-lev: ambiente. Factura de Begoña: a Iñaki al inicio. Bono de 2.000 créditos: solo a Miren, en privado. Receta: Escena 1.2.", "Ambiente · Lazos"),
 ("08", "Archivo de Gurutzeta: listado, acta de defunción y orden de traslado", "Escena 1.2, cuando abren el archivo. La orden con el sello de Amaia: solo si su jugadora lo acepta.", "Fase 1"),
 ("09", "Pantallas CRT: baliza de Ane, volcado del disquete, terminal del Auditor", "Baliza: Escena 1.1 (la examina la Biohacker). Terminal: cuando los Auditores llegan a la tasca, o si se lo quitan. Volcado: tras hackear la lista de candidatos.", "Fase 1"),
 ("10", "Mapa de acceso al búnker -4 (decodificado del puerto de Ane)", "Escena 2.2: lo extrae el Dr. Bittor Albéniz con su decodificador. No antes.", "Fase 2 → 4"),
 ("11", "Relojes: Limpieza, Degradación de Ane, Alarma de la Cúpula, Cordón", "Limpieza y Ane: a la vista desde la Escena 1.1. Alarma: al cruzar el control de la Torre (Fase 3). Cordón: cuando llega Limpieza.", "Mesa"),
 ("12", "Fichas: Auzolan, condiciones y etiquetas de entorno", "Siempre a mano. Coloca la condición sobre la ficha de quien la sufre.", "Mesa"),
 ("13", "Equipo de La Margen (6) + 3 dosis de Neuro-Ciclotox", "Equipo: al crear personajes o al conseguirlo. Dosis: Escena 1.2, o si Iñaki tira de su acceso.", "Mesa"),
 ("14", "Botín callejero 1d10 (10 cartas)", "Al registrar a un Auditor derribado o un vertedero del Distrito 7: tira 1d10 y entrega la carta.", "Azar"),
 ("15", "Epílogo: acta reservada del Directorio, folleto tachado y la cinta de Ane", "Folleto: botín 1d10 = 6. Cinta y etiqueta: escena de «La cinta de Ane». El acta: léela o entrégala al cerrar la campaña.", "Epílogo"),
]

def html():
    rows = "".join(f'<tr><td class="n">{n}</td><td class="pz">{p}</td><td>{c}</td><td class="pi">{pi}</td></tr>' for n, p, c, pi in FILAS)
    return f'''
<section class="page portada">
<style>
.portada{{background:#fff url(img/dossier.jpg) center/cover;padding:11mm 12mm 0}}
.portada .top{{display:flex;align-items:center;gap:3mm;font:600 9pt "Chakra Petch";letter-spacing:.2em;color:var(--cyanosc)}}
.portada h1{{font:58pt/.86 "Bebas Neue";margin:2mm 0 0;color:var(--night);letter-spacing:.01em}}
.portada h1 span{{color:var(--azul)}}
.portada .sub{{font:italic 11.5pt "Source Serif 4";margin:1.6mm 0 3.4mm;color:var(--suave)}}
.portada .aviso{{background:var(--night);color:#dfe7ea;padding:2.4mm 4mm;font:9.4pt/1.32 "Barlow Semi Condensed";border-left:3mm solid var(--magenta);margin-bottom:3mm}}
.portada .aviso b{{color:var(--cyan);font:600 9.4pt "Chakra Petch";letter-spacing:.08em}}
.portada table{{width:100%;border-collapse:collapse;font-size:8.2pt;line-height:1.2}}
.portada th{{background:var(--night);color:var(--cyan);font:600 8pt "Chakra Petch";letter-spacing:.12em;text-align:left;padding:1.3mm 2mm}}
.portada td{{padding:1.15mm 2mm;border-bottom:.25mm solid #c9d0d3;vertical-align:top}}
.portada tr:nth-child(even) td{{background:rgba(229,241,250,.75)}}
.portada td.n{{font:17pt/1 "Bebas Neue";color:var(--azul);width:10mm;text-align:center}}
.portada td.pz{{font-weight:600;width:54mm}}
.portada td.pi{{font:600 7pt "Chakra Petch";letter-spacing:.05em;color:var(--magosc);width:18mm;text-align:center}}
.portada .cols{{display:flex;gap:4mm;margin-top:3mm}}
.portada .box{{flex:1;border:.4mm solid var(--night);padding:2.2mm 3mm;font-size:8.3pt;line-height:1.28;background:rgba(255,255,255,.8)}}
.portada .box h3{{font:600 9pt "Chakra Petch";letter-spacing:.12em;margin:0 0 1mm;color:var(--azul)}}
.portada .box ul{{margin:0;padding-left:3.6mm}}
.portada .sello{{position:absolute;right:13mm;top:12mm;width:36mm;height:36mm;border-radius:50%;border:.9mm solid var(--magenta);color:var(--magenta);
  font:600 8.6pt/1.15 "Chakra Petch";text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(10deg);letter-spacing:.08em;opacity:.9}}
</style>
<div class="sello">{izar(7,"#FF2D78")}CONFIDENCIAL<br>SOLO DIRECTOR<br>· 2084 ·</div>
<div class="top">{logo_orekak(8)} SISTEMA ZINA · MATERIAL DE MESA · LA LOTERÍA AZUL</div>
<h1>ATREZZO<br><span>IMPRIMIBLE</span></h1>
<div class="sub">NeoBilbao 2084 · Distrito 7 «La Margen» — 14 páginas de objetos para imprimir, recortar y repartir</div>
<div class="aviso"><b>CERO SPOILERS DENTRO DE LAS LÍNEAS DE CORTE.</b> Todo lo que va dentro del recuadro (✂) es lo que el personaje tiene en la mano. Lo que debe saber solo el Director (número de pieza, cuándo se entrega) está en el pie de cada página, fuera del corte: al recortar, desaparece. No repartas nada antes de la escena indicada.</div>
<table><tr><th>PÁG.</th><th>PIEZA</th><th>CUÁNDO SE ENTREGA</th><th>MOMENTO</th></tr>{rows}</table>
<div class="cols">
<div class="box"><h3>CÓMO IMPRIMIR</h3><ul>
<li>Al <b>100 %</b> («tamaño real», sin «ajustar a página»). Las páginas 06 y 10 son apaisadas.</li>
<li>Papel de 80–90 g para documentos y tickets; <b>cartulina de 200–250 g</b> para 05, 11, 12, 13 y 14.</li>
<li>Las pantallas CRT (09) gastan tinta: imprímelas en «calidad normal», no en «borrador».</li></ul></div>
<div class="box"><h3>QUIÉN SABE QUÉ</h3><ul>
<li>Cada pregenerado guarda un secreto (04): <b>no obligues</b> a revelarlo.</li>
<li><b>Miren</b> lleva la foto de Ane y el recibo del bono; <b>Iñaki</b>, la factura de oxígeno de Begoña.</li>
<li>Sin pregenerados, entrega solo 02, 03, 06 y las piezas de escena.</li></ul></div>
</div>
{dirnote(1, "Portada y guía de entrega", "No se entrega · solo para el Director")}
</section>'''

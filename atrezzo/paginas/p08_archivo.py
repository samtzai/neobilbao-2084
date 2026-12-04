from common import dirnote, izar, logo_orekak, barcode

FILAS = [
 ("PA-82-031", "ATXA, LOREA", "2082", "NO CONSTA", "BAJA", "PARADA CARDIORRESP."),
 ("PA-82-077", "OLANO, XABIER", "2082", "NO CONSTA", "BAJA", "PARADA CARDIORRESP."),
 ("PA-83-012", "IBARGUREN, JONE", "2083", "NO CONSTA", "BAJA", "PARADA CARDIORRESP."),
 ("PA-83-058", "LASA, ASIER", "2083", "NO CONSTA", "BAJA", "PARADA CARDIORRESP."),
 ("PA-83-090", "ZABALA, OIER", "2083", "NO CONSTA", "BAJA", "PARADA CARDIORRESP."),
 ("PA-84-004", "ETXEBERRIA, NAGORE", "2084", "NO CONSTA", "BAJA", "PARADA CARDIORRESP."),
 ("PA-84-041", "GARATE, ANE", "2084", "NO CONSTA", "BAJA", "ACTA EN TRÁMITE"),
]

def html():
    rows = "".join(f'<tr{" class=hl" if "GARATE" in r[1] else ""}>' + "".join(f"<td>{c}</td>" for c in r) + "<td>DPE-IZAR</td></tr>" for r in FILAS)
    return f'''
<section class="page archivo">
<style>
.archivo .pij{{left:10mm;top:10mm;width:190mm;height:104mm;background:#fbfbf7;
  background-image:radial-gradient(circle,#fff 1.5mm,#cfd3cf 1.6mm,transparent 1.75mm),radial-gradient(circle,#fff 1.5mm,#cfd3cf 1.6mm,transparent 1.75mm),
  repeating-linear-gradient(180deg,#dcefe1 0 8.47mm,#fbfbf7 8.47mm 16.93mm);
  background-size:12.7mm 12.7mm,12.7mm 12.7mm,100% 100%;background-position:-1.1mm 2mm,183.4mm 2mm,0 22mm;background-repeat:repeat-y,repeat-y,no-repeat;
  font:8.6pt/1.42 "IBM Plex Mono";color:#2a2f33;padding:5mm 13mm 0}}
.archivo .pij::after{{content:"";position:absolute;top:0;bottom:0;left:10mm;right:10mm;border-left:.25mm dashed #b6bdb8;border-right:.25mm dashed #b6bdb8;pointer-events:none}}
.archivo .pij .h{{display:flex;justify-content:space-between;font-weight:bold}}
.archivo .pij table{{width:100%;border-collapse:collapse;margin-top:2.6mm;font-size:7.7pt}}
.archivo .pij th{{text-align:left;border-bottom:.3mm solid #2a2f33;font-weight:bold;padding:.5mm 1mm}}
.archivo .pij td{{padding:1.45mm 1mm;white-space:nowrap}}
.archivo .pij tr.hl td{{text-decoration:underline wavy #E0242F .25mm}}
.archivo .pij .fin{{margin-top:2.6mm}}
.archivo .acta{{left:10mm;top:128mm;width:104mm;height:150mm;background:#fff url(img/dossier.jpg) center/cover;padding:6mm 6mm}}
.archivo .acta .t{{display:flex;align-items:center;gap:2mm;border-bottom:.6mm solid var(--night);padding-bottom:1.6mm}}
.archivo .acta .t b{{font:17pt/.95 "Bebas Neue";color:var(--night)}}
.archivo .acta .t small{{display:block;font:600 6pt "Chakra Petch";letter-spacing:.14em;color:var(--suave)}}
.archivo .campo{{display:flex;border-bottom:.25mm solid #b9c1c4;font:8.2pt/1.3 "Barlow Semi Condensed";padding:2.2mm 0}}
.archivo .campo span{{width:30mm;flex:none;font:600 6.4pt/1.9 "Chakra Petch";letter-spacing:.08em;color:var(--suave)}}
.archivo .campo i{{font:normal 9pt "Special Elite";color:#222}}
.archivo .sello{{position:absolute;right:7mm;bottom:20mm;width:40mm;height:40mm;border-radius:50%;border:.9mm solid #c4252f;color:#c4252f;opacity:.82;transform:rotate(-16deg);
  display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font:600 5.8pt/1.15 "Chakra Petch";letter-spacing:.06em}}
.archivo .sello b{{font:11pt/1 "Bebas Neue";letter-spacing:.06em;margin:.6mm 0}}
.archivo .firma{{position:absolute;left:8mm;bottom:9mm;font:14pt "Kalam";color:#1d3f9e;transform:rotate(-3deg)}}
.archivo .firma small{{display:block;font:600 5.6pt "Chakra Petch";letter-spacing:.1em;color:var(--suave);transform:none}}
.archivo .orden{{left:122mm;top:128mm;width:78mm;height:150mm;background:#fff url(img/dossier.jpg) center/cover;padding:6mm 5.4mm}}
.archivo .orden h3{{margin:2mm 0 1.4mm;font:16pt/.95 "Bebas Neue";color:var(--night)}}
.archivo .orden p{{font:9.4pt/1.4 "Source Serif 4";margin:0 0 1.6mm}}
.archivo .orden .cab{{font:600 6pt "Chakra Petch";letter-spacing:.12em;color:var(--suave);display:flex;align-items:center;gap:1.4mm}}
.archivo .goma{{position:absolute;left:7mm;bottom:14mm;width:54mm;border:.8mm solid #2347a6;color:#2347a6;padding:1.4mm 2mm;transform:rotate(-5deg);opacity:.85;
  font:600 6pt/1.25 "Chakra Petch";letter-spacing:.06em;text-align:center}}
.archivo .goma b{{display:block;font:12pt/1.05 "Bebas Neue";letter-spacing:.08em}}
.archivo .orden .ref{{position:absolute;left:5.4mm;bottom:4mm;font:6pt "Share Tech Mono";color:var(--suave)}}
</style>
<div class="cut pij">
<div class="h"><span>DISPENSARIO DE GURUTZETA PERIFÉRICO</span><span>ARCHIVO CENTRAL · TERMINAL A-12</span></div>
<div>CONSULTA........: EXPEDIENTES «PROGRAMA AZUL» · GANADORES 2082–2084</div>
<div>SOLICITANTE.....: GUARDIA ADMINISTRATIVA · TURNO DE NOCHE</div>
<div>FECHA...........: 02.12.2084  03:14</div>
<table><tr><th>Nº EXP.</th><th>GANADOR</th><th>AÑO</th><th>TRASLADO CÚPULA</th><th>ESTADO</th><th>CAUSA</th><th>SELLO</th></tr>{rows}</table>
<div class="fin">7 REGISTROS · 0 CERTIFICADOS DE TRASLADO A LA CÚPULA DORADA · 6 ACTAS DE DEFUNCIÓN</div>
<div>SELLO DPE-IZAR = DIVISIÓN DE PROYECTOS ESPECIALES IZAR · ACCESO RESTRINGIDO</div>
<div>AVISO: CONSULTA REGISTRADA · NOTIFICACIÓN AUTOMÁTICA A AUDITORÍA CÍVICA</div><div>*** FIN DEL LISTADO ***</div>
</div>
<div class="cut acta">
<div class="t">{logo_orekak(9)}<div><small>OREKAK-CORP SALUD · REGISTRO CIVIL DEL DISTRITO 7</small><b>ACTA DE DEFUNCIÓN</b></div></div>
<div class="campo"><span>Nº DE EXPEDIENTE</span><i>PA-84-004</i></div>
<div class="campo"><span>NOMBRE</span><i>Nagore Etxeberria</i></div>
<div class="campo"><span>CONDICIÓN</span><i>Ganadora Programa Azul (2084)</i></div>
<div class="campo"><span>LUGAR</span><i>Torre Orekak · nivel reservado</i></div>
<div class="campo"><span>CAUSA</span><i>Parada cardiorrespiratoria</i></div>
<div class="campo"><span>AUTOPSIA</span><i>No procede</i></div>
<div class="campo"><span>COMUNICACIÓN</span><i>No comunicar a la familia</i></div>
<div class="sello">{izar(7,"#c4252f")}<b>DIV. PROYECTOS<br>ESPECIALES IZAR</b>CONFIDENCIAL</div>
<div class="firma">pp. Dirección de Investigación<small>FIRMA AUTORIZADA</small></div>
</div>
<div class="cut orden">
<div class="cab">{logo_orekak(5)} SUBDIRECCIÓN DE AUDITORÍA CÍVICA</div>
<h3>ORDEN DE TRASLADO INTERNO</h3>
<p><b>Sujeto:</b> Garate, Ane · Exp. PA-84-041</p>
<p><b>Origen:</b> Torre Orekak · fase de pruebas (4 meses)</p>
<p><b>Destino:</b> <span style="font-family:'Share Tech Mono'">CLUSTER THETA</span></p>
<p><b>Fecha de efecto:</b> 20.10.2084</p>
<p><b>Motivo:</b> resistencia sináptica sobresaliente.</p>
<p><b>Observaciones:</b> apta para integración en nodo. No comunicar a la familia.</p>
<p><b>Notificar a:</b> División de Proyectos Especiales IZAR.</p>
<div class="goma">SUBDIRECCIÓN · EXPEDIENTES<b>VISTO BUENO</b>A. ETXEZARRETA · ÍNDICE AZUL</div>
<div class="ref">REF. SAC/TR/84-1020 · COPIA DE ARCHIVO</div>
</div>
{dirnote(8, "Archivo de Gurutzeta · acta de defunción · orden de traslado", "Escena 1.2 · la orden con el sello de Amaia, solo si su jugadora lo acepta")}
</section>'''

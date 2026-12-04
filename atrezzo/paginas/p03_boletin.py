from common import dirnote, logo_orekak, logo_azul, barcode

def html():
    return f'''
<section class="page boletin">
<style>
.boletin .hoja{{left:12mm;top:11mm;width:186mm;height:168mm;background:#fff url(img/dossier.jpg) center/cover;padding:6mm 7mm}}
.boletin .mast{{display:flex;align-items:flex-end;justify-content:space-between;border-bottom:1.4mm solid var(--night);padding-bottom:1.6mm}}
.boletin .mast h2{{margin:0;font:40pt/.82 "Bebas Neue";letter-spacing:.02em;color:var(--night)}}
.boletin .mast h2 span{{color:var(--cyan);-webkit-text-stroke:.25mm var(--night)}}
.boletin .mast .d{{text-align:right;font:8pt/1.35 "Share Tech Mono";color:var(--suave)}}
.boletin .fran{{display:flex;justify-content:space-between;font:600 7pt "Chakra Petch";letter-spacing:.16em;color:#fff;background:var(--night);padding:.9mm 2mm;margin-top:1mm}}
.boletin .cols{{display:grid;grid-template-columns:1.62fr 1fr;gap:5mm;margin-top:3.4mm}}
.boletin h3{{font:27pt/.95 "Bebas Neue";margin:0 0 1.6mm;color:var(--night)}}
.boletin .ent{{font:italic 10pt/1.3 "Source Serif 4";color:var(--suave);margin-bottom:2mm}}
.boletin .art{{font:9.3pt/1.36 "Source Serif 4";text-align:justify;hyphens:auto}}
.boletin .art p{{margin:0 0 1.6mm}}
.boletin .foto{{float:right;width:34mm;height:44mm;margin:0 0 1.6mm 3mm;background:url(img/ane_ganadora.jpg) center 20%/cover;filter:grayscale(1) contrast(1.1);border:.4mm solid var(--night)}}
.boletin .pie{{clear:both;font:7pt "Share Tech Mono";color:var(--suave)}}
.boletin .breve{{border-top:.6mm solid var(--night);padding-top:1.4mm;margin-bottom:2.6mm;font:8.8pt/1.3 "Barlow Semi Condensed"}}
.boletin .breve b{{display:block;font:600 8.6pt "Chakra Petch";letter-spacing:.06em;color:var(--azul);margin-bottom:.4mm}}
.boletin .anuncio{{border:.5mm solid var(--night);padding:2mm;display:flex;gap:2mm;align-items:center;font:600 8pt/1.15 "Chakra Petch";letter-spacing:.03em}}
.boletin .anuncio i{{font:400 7.6pt "Barlow Semi Condensed";letter-spacing:0;display:block;margin-top:.6mm;font-style:normal;color:var(--suave)}}
.boletin .clasif{{margin-top:4mm;border-top:1.2mm solid var(--night);padding-top:2mm;display:grid;grid-template-columns:22mm repeat(4,1fr);gap:3mm;font:8pt/1.28 "Barlow Semi Condensed"}}
.boletin .clasif .t{{font:15pt/.95 "Bebas Neue";color:var(--azul)}}
.boletin .clasif b{{display:block;font:600 7.6pt "Chakra Petch";letter-spacing:.04em}}
.boletin .clasif div{{border-left:.3mm solid #c3c9cc;padding-left:2mm}}
.boletin .clasif .t{{border:0;padding:0}}
.boletin .com{{left:12mm;top:202mm;width:186mm;height:78mm;background:#fff;border:.6mm solid var(--night);overflow:hidden}}
.boletin .com .cab{{background:var(--rojo);color:#fff;display:flex;align-items:center;gap:3mm;padding:2mm 5mm;font:600 10pt "Chakra Petch";letter-spacing:.12em;white-space:nowrap}}
.boletin .com .cab .r{{margin-left:auto;font:8pt "Share Tech Mono";letter-spacing:.06em}}
.boletin .com .cuerpo{{padding:4mm 6mm;display:grid;grid-template-columns:1fr 40mm;gap:6mm}}
.boletin .com h4{{margin:0 0 2mm;font:25pt/.95 "Bebas Neue";color:var(--night)}}
.boletin .com p{{margin:0 0 1.8mm;font:9.4pt/1.34 "Source Serif 4"}}
.boletin .com .lado{{border-left:.4mm dashed #999;padding-left:4mm;font:7.6pt/1.35 "Share Tech Mono";color:var(--suave)}}
.boletin .com .firma{{font:600 8pt "Chakra Petch";letter-spacing:.1em;color:var(--night);margin-top:2mm}}
</style>
<div class="cut hoja">
 <div class="mast"><h2>NB<span>·</span>RED <span>NOTICIAS</span></h2>
  <div class="d">BOLETÍN DEL DISTRITO 7 «LA MARGEN»<br>EDICIÓN DE JUNIO DE 2084 · Nº 0613<br>IMPRESO EN TERMINAL PÚBLICO · 0,5 CR</div></div>
 <div class="fran"><span>CON LA COLABORACIÓN DE OREKAK-CORP</span><span>SIRIMIRI: ÁCIDO MODERADO</span><span>MAG-LEV L4: CADA 6 MIN</span></div>
 <div class="cols">
  <div>
   <h3>UNA INGENIERA DE LA MARGEN GANA LA LOTERÍA AZUL</h3>
   <div class="ent">Ane Garate, ingeniera de telecomunicaciones del Distrito 7, se muda a la Cúpula Dorada con empleo ejecutivo y aire puro para siempre.</div>
   <div class="art"><div class="foto"></div>
    <p>La noticia corrió por los bloques colmena más rápido que el sirimiri. Ane Garate, criada en La Margen, ha sido seleccionada por el <b>Programa Azul de Excelencia Ciudadana</b> tras obtener una calificación sobresaliente en su test del Índice Azul.</p>
    <p>«Es el orgullo de la vecindad», repetían anoche en las tascas bajo el viaducto de la Línea 4, donde el barrio entero salió a celebrarlo con kalimotxo sintético. Su hermana, Miren Garate, no podía contener las lágrimas.</p>
    <p>Fuentes de Orekak-Corp confirman que la ganadora será trasladada a la Torre Orekak para completar su adaptación antes de instalarse bajo la primera cubierta de la Cúpula. <i>«El talento tiene su recompensa»</i>, recordó un portavoz.</p>
    <div class="pie">Foto: Programa Azul · Orekak-Corp</div></div>
  </div>
  <div>
   <div class="breve"><b>CRÉDITOS DE OXÍGENO</b>Nuevas tarifas del aire doméstico a plazos mensuales. Un Índice Azul alto garantiza el caudal completo del respirador.</div>
   <div class="breve"><b>GURUTZETA PERIFÉRICO</b>La unidad de psiquiatría de agudos de la planta baja atiende los «episodios de desorientación cívica». Acuda con su Barik.</div>
   <div class="breve"><b>SUBDIRECCIÓN DE AUDITORÍA CÍVICA</b>Los tornos de la Estación Mag-Lev Central calculan su Índice Azul en tiempo real. Colabore: informar de tecnología no registrada bonifica su test.</div>
   <div class="breve"><b>SIRIMIRI ÁCIDO</b>Circule siempre con paraguas de polímero homologado. La ropa sintética no resiste más de unas semanas.</div>
   <div class="anuncio">{logo_azul(12)}<div>¿ESTUDIAS PARA EL ÍNDICE AZUL?<i>Cuadernos de examen oficiales en tu dispensario. La próxima puede ser tu familia.</i></div></div>
  </div>
 </div>
 <div class="clasif"><div class="t">ANUNCIOS · DISTRITO 7</div>
  <div><b>TASCA «ZULO»</b> Bajo el viaducto de la Línea 4. Cerveza sintética y kalimotxo fosforescente. Pregunte por Jon Ander.</div>
  <div><b>PARAGUAS DE POLÍMERO</b> Homologados contra el sirimiri. Mangos reforzados. Puestos de la Estación Mag-Lev Central.</div>
  <div><b>TABACO «IBAIZABAL»</b> El sabor de la Ría. Venta autorizada en estancos con licencia Orekak.</div>
  <div><b>SE BUSCA CELADOR</b> Turnos dobles, Dispensario de Gurutzeta Periférico. Índice Azul mínimo: 60.</div>
 </div>
</div>
<div class="cut com">
 <div class="cab">{logo_orekak(6,"#fff","#fff")} COMUNICADO URGENTE · OREKAK-CORP <span class="r">TODAS LAS PANTALLAS · DIC. 2084</span></div>
 <div class="cuerpo"><div>
  <h4>SABOTAJE TERRORISTA CONTRA EL PROGRAMA DE EXCELENCIA</h4>
  <p>La dirección de Orekak-Corp informa a la ciudadanía de La Margen de que las imágenes difundidas en las pantallas del Distrito 7 sobre el llamado «Proyecto IZAR» son <b>un sabotaje terrorista de elementos marginales contra el legítimo Programa de Excelencia</b>.</p>
  <p>Como medida de protección, el Programa Azul de Excelencia Ciudadana queda <b>cancelado con efecto inmediato</b>. Se ruega a los vecinos que permanezcan en sus domicilios y respeten los cordones de seguridad.</p>
  <div class="firma">OREKAK-CORP · EL TALENTO TIENE SU RECOMPENSA</div></div>
  <div class="lado">REF: OC/COM/84-12<br>CANAL: NB·RED / CRT<br>PRIORIDAD: MÁXIMA<br>ZONA: DISTRITO 7<br><br>Toque de queda en los accesos al subsuelo y a las Bocas del Colector.<br><br>{barcode("OC-COM-8412", 34, 9)}</div>
 </div>
</div>
{dirnote(3, "Boletín NB·Red (arriba) · Comunicado urgente (abajo)", "Boletín: antes de la Escena 1.1 · Comunicado: epílogo, solo si se divulgó la verdad")}
</section>'''

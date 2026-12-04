from common import dirnote, logo_orekak, logo_azul, qr

def html():
    tiras = "".join(f'<div class="tira"><span><b>ÍNDICE AZUL</b><br>D7 · TEST {k:02d}</span></div>' for k in range(1, 10))
    return f'''
<section class="page cartel">
<style>
.cartel .poster{{left:10mm;top:10mm;width:190mm;height:262mm;background:#fff url(img/cartel.jpg) center/cover;overflow:hidden}}
.cartel .cab{{position:absolute;left:0;right:0;top:0;height:11mm;background:var(--night);color:#fff;display:flex;align-items:center;gap:3mm;padding:0 6mm;
  font:600 9pt "Chakra Petch";letter-spacing:.26em}}
.cartel .cab .r{{margin-left:auto;color:var(--cyan);font-family:"Share Tech Mono";letter-spacing:.1em}}
.cartel .fondo{{position:absolute;left:0;right:0;top:11mm;height:120mm;background:url(img/pasillo_cupula.jpg) center 40%/cover;
  -webkit-mask-image:linear-gradient(#000 55%,transparent);mask-image:linear-gradient(#000 55%,transparent);opacity:.95}}
.cartel .velo{{position:absolute;left:0;right:0;top:11mm;height:120mm;background:linear-gradient(180deg,rgba(10,132,255,.18),rgba(255,255,255,0) 80%)}}
.cartel .marco{{position:absolute;left:60mm;top:24mm;width:70mm;height:88mm;border:2.2mm solid #fff;box-shadow:0 0 0 .6mm var(--azul),0 3mm 8mm rgba(0,0,0,.35);
  background:url(img/ane_ganadora.jpg) center 20%/cover}}
.cartel .cinta{{position:absolute;left:46mm;top:104mm;width:98mm;background:var(--azul);color:#fff;text-align:center;padding:1.6mm 2mm;
  font:600 9pt "Chakra Petch";letter-spacing:.2em;transform:rotate(-2deg);box-shadow:0 1mm 0 var(--night)}}
.cartel .cinta b{{display:block;font:24pt/1 "Bebas Neue";letter-spacing:.06em}}
.cartel .azul{{position:absolute;right:8mm;top:16mm}}
.cartel h1{{position:absolute;left:8mm;right:8mm;top:131mm;margin:0;text-align:center;font:47pt/.9 "Bebas Neue";color:var(--night);letter-spacing:.015em}}
.cartel h1 span{{color:var(--azul)}}
.cartel .prom{{position:absolute;left:14mm;right:14mm;top:173mm;display:flex;justify-content:space-between;gap:3mm}}
.cartel .prom div{{flex:1;border-top:1mm solid var(--azul);padding-top:1.6mm;font:600 10.5pt/1.15 "Chakra Petch";text-align:center;color:var(--night)}}
.cartel .prom small{{display:block;font:400 8pt "Barlow Semi Condensed";color:var(--suave);letter-spacing:.02em;margin-top:.6mm}}
.cartel .txt{{position:absolute;left:14mm;right:46mm;top:193mm;font:10pt/1.32 "Source Serif 4";color:#23292e}}
.cartel .txt b{{font-family:"Chakra Petch";color:var(--azul)}}
.cartel .qrw{{position:absolute;right:15mm;top:192mm}}
.cartel .qrl{{position:absolute;right:12mm;top:216mm;width:30mm;text-align:center;font:6.5pt "Share Tech Mono";color:var(--suave)}}
.cartel .letra{{position:absolute;left:14mm;right:44mm;top:224mm;font:6.2pt/1.25 "Barlow Semi Condensed";color:#6b7378}}
.cartel .tiras{{position:absolute;left:0;right:0;bottom:0;height:23mm;display:flex;border-top:.35mm dashed #777}}
.cartel .tira{{flex:1;border-left:.3mm dashed #999;position:relative;font:6pt/1.25 "Share Tech Mono";color:#333}}
.cartel .tira span{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) rotate(-90deg);white-space:nowrap;text-align:center}}
.cartel .tira b{{font:600 6.6pt "Chakra Petch";color:var(--azul)}}
.cartel .tira:first-child{{border-left:0}}
</style>
<div class="cut poster">
 <div class="fondo"></div><div class="velo"></div>
 <div class="cab">{logo_orekak(7,"#fff")} OREKAK-CORP PRESENTA <span class="r">NB·D7 // 2084</span></div>
 <div class="azul">{logo_azul(24)}</div>
 <div class="marco"></div>
 <div class="cinta">GANADORA DE LA LOTERÍA AZUL<b>ANE GARATE</b>Ingeniera de telecomunicaciones · Distrito 7</div>
 <h1>EL TALENTO TIENE<br><span>SU RECOMPENSA</span></h1>
 <div class="prom"><div>PISO EN LA<br>CÚPULA DORADA<small>bajo la primera cubierta</small></div><div>EMPLEO<br>EJECUTIVO<small>en la Torre Orekak</small></div><div>AIRE PURO<br>PARA SIEMPRE<small>sin cuota de oxígeno</small></div></div>
 <div class="txt"><b>PROGRAMA AZUL DE EXCELENCIA CIUDADANA.</b> Si eres un ciudadano ejemplar, si sacas buenas notas en tus evaluaciones y mantienes un Índice Azul impecable, la corporación te selecciona. Estudia. No protestes. Mantén limpio tu expediente. <i>La próxima puede ser tu familia.</i></div>
 <div class="qrw">{qr("PROGRAMA-AZUL-D7-ANE-GARATE", 24, "#0E1319")}</div>
 <div class="qrl">Consulta tu Índice Azul en cualquier torno de tu Barik</div>
 <div class="letra">Bases del sorteo depositadas en la Subdirección de Auditoría Cívica. Los tests psicotécnicos, analíticas y pruebas de reflejos se realizan en los centros de salud concertados (Dispensario de Gurutzeta Periférico). Recuerda: informar de tecnología no registrada o de tabaco de contrabando en tu bloque <b>bonifica tu test</b>. Se prohíbe arrancar, tapar o pintar este cartel · Orekak-Corp, Distrito 7.</div>
 <div class="tiras">{tiras}</div>
</div>
{dirnote(2, "Cartel del Programa Azul", "Ambiente desde la Escena 1.1 · pegado en la pared del Zulo")}
</section>'''

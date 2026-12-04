from common import dirnote, izar

# Texto literal de chapters/07_arquetipos.tex
PJ = [
 ("jon", "Jon «Txakur» Elorriaga", "El Sabueso",
  "Sigues cobrando de los Auditores por chivatazos menores. Nadie en la cuadrilla lo sabe.",
  "Tu hija Leire, de 14 años, estudia por las noches para el Índice Azul. Promesa: no dejarás que la elijan."),
 ("nerea", "Nerea Urkiza", "La Biohacker",
  "Cuando trabajabas para Orekak-Corp escribiste parte del test de aptitud del Índice Azul. Tu código seleccionó a Ane.",
  "Tu hermano pequeño Koldo friega los suelos de la Torre Orekak en el turno de noche. Promesa: sacarle de allí antes de que vea algo."),
 ("inaki", "Iñaki Zubiaur", "El Celador",
  "Hace dos semanas viste a Ane salir de agudos con un puerto en la nuca y firmaste el parte como «alta voluntaria».",
  "Tu madre, Begoña, está en la planta nueve de Gurutzeta con una deuda de oxígeno que crece cada día. Promesa: pagar su aire."),
 ("amaia", "Amaia Etxezarreta", "La Burócrata",
  "Tu sello está en la orden de traslado de Ane Garate al Cluster Theta.",
  "Tu hijo Unai, de 9 años, acaba de aprobar el primer corte del Índice Azul. Promesa: borrar su nombre de la lista."),
 ("miren", "Miren Garate", "El Familiar",
  "Cobraste el «bono de familia del premiado» (2.000 créditos) y lo gastaste en el aire de Josune.",
  "Tu hermana, Ane Garate. Promesa: traerla a casa. Tu hija Josune, de 9 años, habla del Programa Azul como de un cuento de hadas."),
]
OBJ = {"jon": "Grieta: enciendes cerillas sin tener cigarro.", "nerea": "Grieta: haces clic con un bolígrafo.",
       "inaki": "Grieta: tarareas boleros cuando estás a punto de romperte.", "amaia": "Grieta: ordenas los objetos de la mesa en ángulo recto.",
       "miren": "Grieta: te tocas la medalla de la Virgen de Begoña."}

def html():
    cards = ""
    for i, (k, n, sub, sec, lazo) in enumerate(PJ):
        x = 13 + (i % 2) * 96; y = 12 + (i // 2) * 91
        cards += f'''<div class="cut sc" style="left:{x}mm;top:{y}mm">
<div class="hd"><span>TU SECRETO</span><span>SOLO LO SABE TU PERSONAJE</span></div>
<div class="bd"><div class="ret" style="background-image:url(img/retrato_{k}.jpg)"></div>
<div class="nm">{n}</div><div class="sb">{sub} · La Margen, 2084</div></div>
<div class="tx">{sec}</div>
<div class="lz"><b>TU LAZO</b> {lazo}</div>
<div class="gr">{OBJ[k]}</div>
<div class="ft">NO SE LO ENSEÑES A NADIE · ÚSALO CUANDO MÁS DUELA</div></div>'''
    foto = f'''<div class="cut polo" style="left:{13+96}mm;top:{12+2*91}mm">
<div class="img"></div><div class="pie">Ane · junio del 84<br><small>«¿La ha visto? Mírela bien.»</small></div>
<div class="nota">RETRATO EN EL BOLSILLO · MIREN GARATE</div></div>'''
    return f'''
<section class="page secretos">
<style>
.secretos{{background:#fff}}
.secretos .sc{{width:88mm;height:84mm;background:#fff url(img/dossier.jpg) center/cover;border:.5mm solid var(--night);overflow:hidden}}
.secretos .hd{{background:var(--night);color:var(--cyan);font:600 7.6pt "Chakra Petch";letter-spacing:.14em;padding:1.5mm 3mm;display:flex;justify-content:space-between}}
.secretos .hd span:last-child{{color:#9aa6ad;letter-spacing:.08em}}
.secretos .bd{{position:relative;height:24mm;padding:3mm 3mm 0 27mm;border-bottom:.3mm solid #b9c1c4}}
.secretos .ret{{position:absolute;left:3mm;top:2mm;width:20mm;height:20mm;border-radius:50%;background:center 16%/cover;border:.7mm solid var(--azul);box-shadow:0 0 0 .5mm var(--night)}}
.secretos .nm{{font:19pt/1 "Bebas Neue";letter-spacing:.02em;color:var(--night)}}
.secretos .sb{{font:600 8pt "Chakra Petch";color:var(--magosc);margin-top:.8mm;letter-spacing:.05em}}
.secretos .tx{{font:11pt/1.3 "Source Serif 4";padding:2.4mm 3.4mm 0;color:#14181c}}
.secretos .lz{{position:absolute;left:3.4mm;right:3.4mm;bottom:12.6mm;font:8.4pt/1.26 "Barlow Semi Condensed";color:var(--suave);border-left:.9mm solid var(--azul);padding-left:2mm}}
.secretos .lz b{{font:600 7.2pt "Chakra Petch";color:var(--azul);letter-spacing:.1em;margin-right:1mm}}
.secretos .gr{{position:absolute;left:3.4mm;right:3.4mm;bottom:6.2mm;font:9pt "Kalam";color:var(--boli)}}
.secretos .ft{{position:absolute;left:0;right:0;bottom:0;background:var(--magenta);color:#fff;font:600 6.6pt "Chakra Petch";letter-spacing:.14em;text-align:center;padding:1mm}}
.secretos .polo{{width:88mm;height:84mm;background:#f7f7f2;box-shadow:inset 0 0 0 .3mm #ccc;padding:5mm 9mm 0}}
.secretos .polo .img{{width:70mm;height:56mm;background:url(img/ane_ganadora.jpg) center 22%/cover;filter:saturate(.85) contrast(1.05);box-shadow:inset 0 0 6mm rgba(0,0,0,.35)}}
.secretos .polo .pie{{font:15pt/1 "Kalam";color:#233;text-align:center;margin-top:2.4mm}}
.secretos .polo .pie small{{font:9.5pt "Kalam";color:#555}}
.secretos .polo .nota{{position:absolute;left:0;right:0;bottom:-0mm;text-align:center;font:600 5.6pt "Chakra Petch";letter-spacing:.14em;color:#b5b9bb}}
</style>
{cards}{foto}
{dirnote(4, "Tarjetas de secreto + foto de Ane", "Antes de la sesión 1 · en privado · la foto, a Miren")}
</section>'''

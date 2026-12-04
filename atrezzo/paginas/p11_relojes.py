from common import dirnote, reloj, logo_orekak, logo_azul

RELOJES = [
    ("LIMPIEZA DE LOS AUDITORES", "Auditoría Cívica", ["", "", "", ""], "4", "SEGMENTOS",
     "Avanza con cada sigilo fallido en La Margen, con un rastro eléctrico de la Biohacker o con un disparo ruidoso. Con la baliza activa: cada diez minutos de indecisión.", "#FF2D78"),
    ("DEGRADACIÓN DE ANE", "Puerto occipital", ["murmura código", "espasmos", "convulsiones", "sin retorno"], "ANE", "4 SEG.",
     "El puerto se recalienta. En el segmento 3: Neuro-Ciclotox o Triaje de Combate, ya.", "#00D4F0"),
    ("ALARMA DE LA CÚPULA", "Torre Orekak", ["", "", "", "", "", ""], "6", "SEGMENTOS",
     "Se abre al cruzar el control de la Torre (Fase 3). Cada sospecha o formulario mal rellenado marca 1. Con 6: cierre hermético.", "#C49E35"),
    ("CORDÓN DE DESCONTAMINACIÓN", "Limpieza Sanitaria", ["", "", ""], "3", "INTERCAMBIOS",
     "Se abre cuando llega Limpieza: avanza uno por intercambio. Al llenarse, gas neurotóxico en la zona.", "#B84A1E"),
]

def html():
    pos = [(12, 14), (110, 14), (12, 140), (110, 140)]
    out = ""
    for (tit, sub, segs, c, s2, txt, acc), (x, y) in zip(RELOJES, pos):
        out += f'''<div class="cut rel" style="left:{x}mm;top:{y}mm">
<div class="hd" style="border-color:{acc}"><small>{sub}</small><b>{tit}</b></div>
<div class="ck">{reloj(segs, 78, fs=15, wrapn=15, centro=c, sub=s2)}</div>
<p>{txt}</p><div class="pie"><span>MARCAR A LÁPIZ</span><span style="color:{acc}">■</span></div></div>'''
    return f'''
<section class="page relojes">
<style>
.relojes .rel{{width:88mm;height:118mm;background:#fff;border:.5mm solid var(--night);border-radius:2mm}}
.relojes .hd{{background:var(--night);color:#fff;padding:2.4mm 3.6mm 2mm;border-bottom:1.4mm solid;border-radius:1.4mm 1.4mm 0 0}}
.relojes .hd small{{display:block;font:600 5.8pt "Chakra Petch";letter-spacing:.2em;color:#9aa6ad;text-transform:uppercase}}
.relojes .hd b{{font:15pt/1 "Bebas Neue";letter-spacing:.04em}}
.relojes .ck{{display:flex;justify-content:center;margin:3mm 0 1.4mm}}
.relojes p{{margin:0 4.4mm;font:8.4pt/1.28 "Barlow Semi Condensed";color:#222}}
.relojes .pie{{position:absolute;left:4mm;right:4mm;bottom:2.4mm;display:flex;justify-content:space-between;font:600 5.6pt "Chakra Petch";letter-spacing:.18em;color:var(--suave)}}
</style>
{out}
<div class="lbl" style="left:12mm;top:264mm;width:186mm;line-height:1.5">Los relojes se ponen a la vista de la mesa. Imprime en cartulina o plastifica y marca con rotulador borrable. Los efectos completos de cada reloj, en la Guía del Director.</div>
{dirnote(11, "Relojes de tensión", "Limpieza y Ane desde la Escena 1.1 · Alarma en la Fase 3 · Cordón cuando llega Limpieza")}
</section>'''

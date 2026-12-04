from common import dirnote

BOTIN = [
 ("Barik corporativa caducada", "Tarjeta de transporte mag-lev con saldo de −140 créditos y marcas de uñas en el plástico.", ""),
 ("Tabaco sintético «Ibaizabal»", "Paquete a medias. Huele a alquitrán y brea, pero calma los nervios.", "Reconfortante en un Desahogo"),
 ("Casete de audio pirateado", "Cinta de cromo con sesiones psiquiátricas corporativas robadas. En el mercado negro se cotiza como droga auditiva.", ""),
 ("Inyector neumático fisurado", "Exactamente una dosis de analgésico militar. Elimina 2 de Zama.", "Deja Aturdido"),
 ("Paraguas de polímero derretido", "Mango de plástico barato y varillas dobladas; agujeros de una tromba ácida reciente.", ""),
 ("Folleto arrugado del Programa Azul", "Una ejecutiva sonriente, tachada en tinta roja: «No son pisos / son féretros».", ""),
 ("Katxi de kalimotxo fosforescente", "Vaso de un litro con restos del brebaje local. Aún brilla un poco en la oscuridad.", ""),
 ("Gafas de sol con HUD fundido", "Montura de pasta negra. El display de cuarzo está roto y solo parpadea la hora: 23:47:00.", ""),
 ("Credstick semibloqueado", "35 créditos corporativos no rastreables: dos tazones de fideos de soja y dos cafés de achicoria.", ""),
 ("Chapa oxidada del Athletic de 1984", "Amuleto traído desde la Tierra por un colono.", "Repite una tirada fallida, 1 vez por sesión"),
]

def html():
    out = ""
    for i, (n, d, ef) in enumerate(BOTIN):
        x, y = (12 if i % 2 == 0 else 108), 12 + (i // 2) * 52
        e = f'<div class="ef">{ef}</div>' if ef else ""
        out += f'<div class="cut bt" style="left:{x}mm;top:{y}mm"><div class="n"><small>1d10</small>{i+1}</div><div class="c"><h4>{n}</h4><p>{d}</p>{e}</div></div>'
    return f'''
<section class="page botin">
<style>
.botin .bt{{width:90mm;height:46mm;background:#fff url(img/mugre.jpg) center/cover;border:.5mm solid var(--night);border-radius:2mm;display:flex;overflow:hidden}}
.botin .bt::before{{content:"";position:absolute;inset:0;background:rgba(255,255,255,.55);z-index:0}}
.botin .bt .n{{position:relative;z-index:1;flex:none;width:16mm;background:var(--night);color:var(--ambar);font:30pt/1 "Bebas Neue";display:flex;flex-direction:column;align-items:center;justify-content:center}}
.botin .bt .n small{{font:600 5.4pt "Chakra Petch";letter-spacing:.14em;color:#9aa6ad;margin-bottom:1mm}}
.botin .bt .c{{position:relative;z-index:1;flex:1;height:100%;box-sizing:border-box;padding:3.6mm 4mm}}
.botin .bt h4{{margin:0 0 1.6mm;font:16.5pt/1 "Bebas Neue";letter-spacing:.03em;color:var(--night)}}
.botin .bt p{{margin:0;font:10.4pt/1.28 "Barlow Semi Condensed";color:#222}}
.botin .bt .ef{{position:absolute;left:3.6mm;bottom:3mm;font:600 6.6pt "Chakra Petch";letter-spacing:.06em;color:#fff;background:var(--acido);padding:.8mm 1.8mm;border-radius:.8mm}}
</style>
{out}
<div class="lbl" style="left:12mm;top:274mm;width:186mm">Bolsillos de un Auditor derribado o un vertedero del Distrito 7: tira 1d10 y entrega la carta.</div>
{dirnote(14, "Botín callejero (1d10)", "Cuando registren a un Auditor o rebusquen en un vertedero")}
</section>'''

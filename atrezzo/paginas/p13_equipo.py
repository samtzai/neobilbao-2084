from common import dirnote, logo_orekak, barcode

S = 'fill="none" stroke="#0E1319" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
ICON = {
 "paraguas": f'<path d="M10,52 Q50,4 90,52 Q80,44 70,52 Q60,44 50,52 Q40,44 30,52 Q20,44 10,52Z" {S}/><path d="M50,52 V84 Q50,92 42,92 Q36,92 36,86" {S}/><circle cx="34" cy="36" r="2.4" fill="#0E1319"/><circle cx="62" cy="30" r="2" fill="#0E1319"/><circle cx="72" cy="42" r="1.6" fill="#0E1319"/>',
 "mascara": f'<path d="M24,30 Q50,14 76,30 L80,56 Q70,80 50,84 Q30,80 20,56Z" {S}/><circle cx="37" cy="42" r="7" {S}/><circle cx="63" cy="42" r="7" {S}/><rect x="40" y="62" width="20" height="18" rx="4" {S}/><path d="M43,68 H57 M43,74 H57" {S}/>',
 "inyector": f'<rect x="14" y="40" width="50" height="20" rx="4" {S}/><path d="M64,46 H76 V54 H64 M76,50 H92" {S}/><path d="M14,46 H6 V54 H14 M24,40 V60 M34,40 V60" {S}/><path d="M30,60 L24,78 H40 L44,60" {S}/>',
 "terminal": f'<rect x="12" y="16" width="76" height="56" rx="6" {S}/><rect x="20" y="24" width="48" height="38" rx="5" {S}/><path d="M26,34 H50 M26,42 H58 M26,50 H44" {S}/><circle cx="78" cy="30" r="3" {S}/><circle cx="78" cy="42" r="3" {S}/><path d="M22,72 V84 H78 V72 M34,8 Q50,0 66,8" {S}/>',
 "linterna": f'<rect x="28" y="38" width="44" height="46" rx="4" {S}/><path d="M28,38 L20,18 H80 L72,38" {S}/><path d="M40,58 H60 M50,52 V64" {S}/><path d="M30,10 L22,2 M50,8 V0 M70,10 L78,2" {S}/>',
 "katxi": f'<path d="M26,14 H74 L68,90 H32Z" {S}/><path d="M28,36 H72" {S}/><path d="M36,50 Q42,46 46,52 M54,62 Q60,58 64,64 M38,72 Q44,68 48,74" {S}/><path d="M60,14 L70,2" {S}/>',
 "ciclotox": f'<path d="M38,10 H62 M42,10 V20 Q34,26 34,34 V84 Q34,92 42,92 H58 Q66,92 66,84 V34 Q66,26 58,20 V10" {S}/><path d="M34,48 H66 M34,70 H66" {S}/><path d="M44,56 H56 M50,51 V61" {S}/>',
}
EQUIPO = [
 ("paraguas", "Paraguas de polímero", ["Improvisado"], "Protege del sirimiri Ácido; se rompe con un fallo."),
 ("mascara", "Máscara con filtro Orekak", ["Consumible"], "Neutraliza gases tóxicos menores; se agota con un 7–9 o un fallo."),
 ("inyector", "Inyector neumático callejero", ["Improvisado", "Discreto"], "Aplica sedante o estimulante a distancia de forcejeo."),
 ("terminal", "Terminal CRT portátil «Kutxa»", ["Pesado", "Ruidoso"], "Permite descifrar puertos de red. Pesa 6 kg y zumba constantemente."),
 ("linterna", "Linterna de petaca de 4.5V", ["Consumible"], "Ilumina 5 metros en túneles Oscuros. Las pilas se agotan con un 7–9 o un fallo."),
 ("katxi", "Katxi de kalimotxo sintético", ["Reconfortante"], "Compartido en un Desahogo, borra 1 de Zama adicional."),
]

def carta(x, y, ic, nom, tags, txt, ciclo=False):
    t = "".join(f'<span class="tag">[{g}]</span>' for g in tags)
    extra = (f'<div class="bc">{barcode("NCX-84-" + str(x) + str(y), 30, 5.4, "#0E1319", "LOTE NCX-84")}</div>' if ciclo else "")
    return (f'<div class="cut eq{" ci" if ciclo else ""}" style="left:{x}mm;top:{y}mm"><div class="top"><small>{"OREKAK-CORP SALUD" if ciclo else "EQUIPO · LA MARGEN"}</small></div>'
            f'<div class="ic"><svg viewBox="0 0 100 100" width="30mm" height="30mm">{ICON[ic]}</svg></div><h4>{nom}</h4><div class="tags">{t}</div><p>{txt}</p>{extra}</div>')

def html():
    xs, ys = [13, 76, 139], [13, 101, 189]
    pos = [(x, y) for y in ys for x in xs]
    out = "".join(carta(*pos[i], *e) for i, e in enumerate(EQUIPO))
    for i in range(3):
        out += carta(*pos[6 + i], "ciclotox", "Neuro-Ciclotox · 1 dosis", ["Consumible"], "Inmunosupresor para portadores de puerto. Estabiliza una crisis de convulsiones del puerto.", ciclo=True)
    return f'''
<section class="page equipo">
<style>
.equipo .eq{{width:58mm;height:82mm;background:#fff;border:.5mm solid var(--night);border-radius:2.6mm;overflow:hidden}}
.equipo .eq .top{{height:6mm;background:var(--night);color:#9fe8f5;padding:0 3mm;display:flex;align-items:center;font:600 5.6pt "Chakra Petch";letter-spacing:.2em}}
.equipo .eq.ci .top{{background:#0f7d63;color:#e3fff4}}
.equipo .eq .ic{{height:34mm;display:flex;align-items:center;justify-content:center;background:repeating-linear-gradient(45deg,#f2f5f6 0 1.4mm,#fff 1.4mm 2.8mm);border-bottom:.3mm solid #c9d0d3}}
.equipo .eq h4{{margin:2.4mm 3mm 1mm;font:13.4pt/1 "Bebas Neue";letter-spacing:.03em;color:var(--night)}}
.equipo .eq .tags{{margin:0 3mm 1.4mm}}
.equipo .eq .tag{{display:inline-block;font:600 6.4pt "Chakra Petch";color:#4A7C2A;margin-right:1.4mm}}
.equipo .eq p{{margin:0 3mm;font:8.4pt/1.22 "Barlow Semi Condensed";color:#222}}
.equipo .eq .bc{{position:absolute;left:3mm;bottom:2.4mm}}
</style>
{out}
<div class="lbl" style="left:13mm;top:276mm;width:184mm">Equipo estándar de La Margen (capítulo 5) · las dosis de Neuro-Ciclotox solo entran en juego si el grupo las consigue.</div>
{dirnote(13, "Cartas de equipo y Neuro-Ciclotox", "Equipo al crear los PJ · Ciclotox en Fase 1 (Celador o Gurutzeta)")}
</section>'''

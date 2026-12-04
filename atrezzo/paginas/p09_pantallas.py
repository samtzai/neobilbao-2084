import math
from common import dirnote, ruido_hex

def pulso(w=150, h=30):
    pts = []
    for i in range(0, w + 1):
        x = i; ph = (i % 37) / 37
        y = h / 2
        if .40 < ph < .44: y -= 11
        elif .44 < ph < .48: y += 9
        elif .48 < ph < .52: y -= 4
        pts.append(f"{x},{y:.1f}")
    return f'<svg width="100%" height="9mm" viewBox="0 0 {w} {h}" preserveAspectRatio="none"><polyline points="{" ".join(pts)}" fill="none" stroke="#FF5A5F" stroke-width="1.4"/></svg>'

def html():
    hx = "<br>".join(" ".join(l[i:i+4] for i in range(0, 16, 4)) for l in ruido_hex("ane-baliza", 6))
    baliza = f'''<div class="ln">KUTXA-TERM 2.3 · ESCÁNER DE FRECUENCIAS</div><div class="ln dim">&gt; barrido banda médica ......... OK</div>
<div class="ln big glow">SEÑAL DETECTADA</div>
<div class="ln">ORIGEN ....: PUERTO OCCIPITAL HEXAGONAL</div><div class="ln">TIPO ......: TELEMETRÍA MÉDICA</div>
<div class="ln">CIFRADO ...: ORK-MED/4 · NO LEGIBLE</div><div class="ln">LED .......: AZUL INTERMITENTE</div>
<div class="ln">EMISIÓN ...: 1 PAQUETE / 10 MIN</div><div class="ln dim hex">{hx}</div>
<div class="ln warn glow">!! SEÑAL TRIANGULABLE · AÍSLELA</div>'''
    filas = [("ATXA, ENEKO", "D7", "71", "EN EVALUACIÓN", ""), ("ELORRIAGA, LEIRE (14)", "D7", "79", "EN EVALUACIÓN", ""),
             ("ETXEZARRETA, UNAI (9)", "D7", "88", "1.ER CORTE APROBADO", ""), ("GARATE, ANE", "D7", "97", "SELECCIONADA", "→ CLUSTER THETA"),
             ("IRIONDO, MAIALEN", "D5", "74", "EN EVALUACIÓN", ""), ("LARRAÑAGA, JOSU", "D7", "66", "DESCARTADO", ""),
             ("SAGARDUI, ITXASO", "D6", "92", "PRESELECCIONADA", ""), ("URRUTIA, PELLO", "D7", "83", "EN EVALUACIÓN", "")]
    tabla = "".join(f'<tr class="{"hl" if "GARATE" in n else ""}"><td>{n}</td><td>{d}</td><td>{i}</td><td>{e}</td><td>{x}</td></tr>' for n, d, i, e, x in filas)
    volcado = f'''<div class="ln">A:\\&gt; TYPE CANDIDAT.DAT | MORE</div>
<div class="ln dim">SUBDIRECCIÓN DE AUDITORÍA CÍVICA · PROGRAMA AZUL · LISTA DE CANDIDATOS · CICLO 2084</div>
<table><tr><th>CANDIDATO</th><th>DIST.</th><th>ÍNDICE</th><th>ESTADO</th><th>DESTINO</th></tr>{tabla}</table>
<div class="ln dim">-- 8 DE 1.204 REGISTROS -- [ESPACIO] CONTINUAR · [ESC] SALIR</div>
<div class="ln">COPIA EN DISQUETE 3.5" ......... COMPLETADA <span class="cur">█</span></div>'''
    auditor = f'''<div class="ln">S.A.C. · TERMINAL PORTÁTIL 0418</div><div class="ln dim">CONSULTA DE ÍNDICE AZUL</div>
<div class="ln">SUJETO ....: GARATE, ANE</div><div class="ln">EXPEDIENTE : PA-84-041</div>
<div class="ln">ÍNDICE ....: <span class="glow">—— SIN DATOS ——</span></div>
<div class="ln warn glow big">PULSO BIOMÉTRICO</div>{pulso()}
<div class="ln">ÚLTIMA SEÑAL: LÍNEA 4 · VIADUCTO</div><div class="ln">PRIORIDAD .: RECOGIDA DISCRETA</div>
<div class="ln dim">AVISAR A LIMPIEZA SANITARIA [S/N] _</div>'''
    def term(x, y, w, h, color, titulo, cuerpo, cls=""):
        return (f'<div class="cut term" style="left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm"><div class="tt">{titulo}</div>'
                f'<div class="crt {color} {cls}" style="height:{h-14}mm"><div class="scr">{cuerpo}</div></div><div class="led"></div></div>')
    return f'''
<section class="page pant">
<style>
.pant .term{{background:linear-gradient(#d9dcd8,#b9bdb7);border-radius:4mm;padding:7mm 5.4mm 0;box-shadow:inset 0 0 0 .4mm #8f948d}}
.pant .term .tt{{position:absolute;left:6mm;top:2mm;font:600 6pt "Chakra Petch";letter-spacing:.18em;color:#4b5156}}
.pant .term .led{{position:absolute;right:6mm;bottom:2.2mm;width:2.2mm;height:2.2mm;border-radius:50%;background:#2ee07a;box-shadow:0 0 1.6mm #2ee07a}}
.pant .crt{{border-radius:3.4mm;box-shadow:inset 0 0 7mm rgba(0,0,0,.9),0 0 0 .8mm #23272b}}
.pant .scr{{position:relative;z-index:1;padding:3.6mm 4.4mm;font:12pt/1.08 "VT323";letter-spacing:.02em}}
.pant .ln.big{{font-size:17pt;margin:.6mm 0}}
.pant .ln.dim{{opacity:.62}}
.pant .ln.warn{{color:#FF6b6b}}
.pant .ln.hex{{font-size:10.5pt;margin:1mm 0}}
.pant table{{width:100%;border-collapse:collapse;margin:1.6mm 0;font:14.6pt/1.18 "VT323"}}
.pant th{{text-align:left;border-bottom:.3mm solid currentColor;font-weight:normal;opacity:.8}}
.pant td{{padding:.3mm 0}}
.pant tr.hl td{{background:#7CFFC4;color:#04120b}}
.pant .cur{{animation:none}}
</style>
{term(12, 12, 92, 104, "cian", "KUTXA-TERM · GAZTETXE DIGITAL", baliza)}
{term(108, 12, 90, 104, "ambar", "S.A.C. · TERMINAL PORTÁTIL", auditor)}
{term(12, 128, 186, 112, "verde", "SUBDIRECCIÓN · ESTACIÓN 12 · VOLCADO", volcado)}
<div class="lbl" style="left:12mm;top:248mm;width:186mm;letter-spacing:.06em;font-weight:500;line-height:1.5">Arriba izquierda: Escena 1.1, cuando la Biohacker examina el puerto de Ane. Arriba derecha: cuando los Auditores llegan a la tasca, o si alguien les arrebata el terminal. Abajo: tras hackear la lista de candidatos del Programa Azul (Ejemplo 2 del capítulo 6). Koldo no aparece; Unai y Leire, sí.</div>
{dirnote(9, "Pantallas CRT", "Baliza: Escena 1.1 · Terminal: llegada de los Auditores · Volcado: tras hackear la lista")}
</section>'''

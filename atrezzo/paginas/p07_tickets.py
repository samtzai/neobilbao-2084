from common import dirnote, logo_orekak, logo_azul, barcode, qr, zigzag

def tk(x, y, w, h, body, cls=""):
    return (f'<div class="cut noclip" style="left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm">'
            f'<div class="ticket {cls}" style="clip-path:{zigzag(teeth=int(w/2.6))}">{body}</div></div>')

def html():
    zulo = f'''<div class="c big">TASCA «ZULO»</div><div class="c">Bajo el viaducto · Línea 4<br>Distrito 7 «La Margen»</div><hr>
<div class="row"><span>FECHA 02.12.2084</span><span>22:18</span></div><div class="row"><span>MESA: RESERVADO</span><span>CAJA 1</span></div><hr>
<div class="row"><span>3 KALIMOTXO FOSFOR.</span><span>13,50</span></div>
<div class="row"><span>2 CERVEZA SINTÉTICA</span><span> 6,00</span></div>
<div class="row"><span>1 KATXI 1 L (BIOLUM.)</span><span> 9,00</span></div>
<div class="row"><span>2 CAFÉ DE ACHICORIA</span><span> 3,00</span></div>
<div class="row"><span>1 TAZÓN FIDEOS SOJA</span><span> 4,50</span></div><hr>
<div class="row b"><span>TOTAL CR</span><span>36,00</span></div>
<div class="row"><span>PAGO</span><span>EFECTIVO</span></div><hr>
<div class="c">*** AQUÍ NO SE HACEN PREGUNTAS ***</div><div class="c sm">Mag-lev cada 6 min · hable bajo</div>'''
    oxi = f'''<div class="c">{logo_orekak(9)}</div><div class="c big">OREKAK-CORP · AIRE</div><div class="c">Suministro de oxígeno medicinal<br>Dispensario de Gurutzeta Periférico</div><hr>
<div class="row"><span>PACIENTE</span><span>ZUBIAUR, BEGOÑA</span></div><div class="row"><span>UBICACIÓN</span><span>PLANTA 9</span></div>
<div class="row"><span>RESPONSABLE</span><span>ZUBIAUR, IÑAKI</span></div><hr>
<div class="row"><span>CAUDAL DIARIO</span><span>  48,00</span></div><div class="row"><span>RECARGO MORA</span><span>  11,20</span></div>
<div class="row"><span>DEUDA ANTERIOR</span><span>2.716,40</span></div><hr>
<div class="row b"><span>ADEUDADO CR</span><span>2.775,60</span></div><hr>
<div class="inv">AVISO · SALDO DE OXÍGENO INSUFICIENTE</div>
<div class="sm">Si la deuda no se regulariza, el caudal del respirador se reducirá al mínimo de supervivencia. La deuda crece cada día. Un Índice Azul alto da derecho a aplazamientos.</div>
<div class="c" style="margin-top:2mm">{barcode("OX-G9-ZUBIAUR", 40, 9)}</div>'''
    bono = f'''<div class="c">{logo_azul(10)}</div><div class="c big">PROGRAMA AZUL</div><div class="c">De Excelencia Ciudadana<br>Abono a familiares</div><hr>
<div class="row"><span>BENEFICIARIA</span><span>GARATE, MIREN</span></div><div class="row"><span>PREMIADA</span><span>GARATE, ANE</span></div><hr>
<div class="row"><span>BONO DE FAMILIA DEL PREMIADO</span></div><div class="row b"><span>ABONO</span><span>+2.000,00</span></div><hr>
<div class="row"><span>RECARGA AIRE DOMICILIO</span><span></span></div><div class="row"><span>  BENEF.: JOSUNE (9)</span><span>-2.000,00</span></div><hr>
<div class="row b"><span>SALDO CR</span><span>0,00</span></div><hr>
<div class="c sm">«El talento tiene su recompensa»<br>Gracias por confiar en Orekak-Corp</div>'''
    def billete(n):
        return f'''<div class="ml"><div class="row"><span class="mlh">MAG-LEV</span><span class="l4">L4</span></div>
<div class="row"><span>ORIGEN</span><span>CENTRAL D7</span></div><div class="row"><span>DESTINO</span><span>FÁBRICAS PERIF.</span></div>
<div class="row"><span>VÁLIDO</span><span>1 TRAYECTO</span></div><div class="sm">Índice Azul verificado en torno · Nº {n}</div>
<div class="c">{barcode(n, 40, 7, "#222", False)}</div></div>'''
    ciclo = f'''<div class="c big">FARMACIA · GURUTZETA</div><div class="c">Orekak-Corp Farma · dispensación</div><hr>
<div class="row"><span>REF.</span><span>NCX-250</span></div><div class="row"><span>LOTE</span><span>84-11-07</span></div><hr>
<div class="lab"><b>NEURO-CICLOTOX</b><span>Inmunosupresor neural</span><span>1 inyección intramuscular · SEMANAL</span><span>Conservar en frío · No interrumpir</span></div>
<div class="row b" style="margin-top:2mm"><span>PVP CR</span><span>310,00</span></div>
<div class="sm">Venta exclusiva Orekak-Corp. La interrupción del tratamiento puede producir fiebre encefálica y supuración en la zona del implante.</div>'''
    torno = f'''<div class="c big">TORNO BIOMÉTRICO 07</div><div class="c">Estación Mag-Lev Central (D7)<br>Subdirección de Auditoría Cívica</div><hr>
<div class="row"><span>BARIK</span><span>D7-····-····</span></div><div class="row"><span>HORA</span><span>06:42:12</span></div><hr>
<div class="row"><span>ÍNDICE AZUL PREVIO</span><span>61</span></div><div class="row"><span>RETRASO LABORAL</span><span>-2</span></div>
<div class="row"><span>COMENTARIO REGISTRADO</span><span>-1</span></div><hr>
<div class="row b"><span>ÍNDICE AZUL</span><span>58</span></div>
<div class="inv">ÍNDICE INFERIOR A 60 · ACCESO RETENIDO</div>
<div class="c">Diríjase a la CABINA DE CONTROL 3.<br>Un agente le atenderá con amabilidad.</div>'''
    return f'''
<section class="page tickets">
<style>
.tickets .noclip{{overflow:visible!important}}
.tickets .ticket{{position:absolute;inset:0;font-size:8.2pt;line-height:1.32}}
.tickets .ticket .big{{font:600 11pt "Chakra Petch";letter-spacing:.06em;margin:.6mm 0}}
.tickets .ticket .b{{font-weight:bold;font-size:9.6pt}}
.tickets .ticket .sm{{font-size:6.8pt;line-height:1.3;color:#444}}
.tickets .ticket .inv{{background:#222;color:#fff;text-align:center;padding:.8mm;font-size:7.8pt;margin:1mm 0}}
.tickets .ml{{border:.4mm solid #222;padding:2mm;margin-bottom:3mm}}
.tickets .mlh{{font:600 10pt "Chakra Petch";letter-spacing:.14em}}
.tickets .l4{{background:var(--magenta);color:#fff;font:12pt/1 "Bebas Neue";padding:.4mm 1.6mm}}
.tickets .lab{{border:.5mm solid #222;padding:2mm;display:flex;flex-direction:column;gap:.4mm;text-align:center}}
.tickets .lab b{{font:600 12pt "Chakra Petch";letter-spacing:.08em}}
</style>
<div class="lbl" style="left:12mm;top:4mm">TICKETS TÉRMICOS · NOVIEMBRE–DICIEMBRE DE 2084</div>
{tk(12, 13, 58, 84, zulo)}
{tk(12, 104, 58, 92, billete("L4-0441-27") + billete("L4-0441-28"))}
{tk(76, 13, 58, 122, oxi)}
{tk(76, 143, 58, 98, torno)}
{tk(140, 13, 58, 88, bono)}
{tk(140, 108, 58, 96, ciclo)}
<div class="lbl" style="left:12mm;top:250mm;width:186mm;line-height:1.5;letter-spacing:.06em;font-weight:500">Bono de familia (arriba a la derecha): solo para la jugadora de Miren, en privado. Factura de oxígeno: para Iñaki (su Lazo). Neuro-Ciclotox: lo que buscan en la Escena 1.2. Torno: ambiente en la Estación (Escena 1.3) o para un PJ que pierda Índice Azul.</div>
{dirnote(7, "Tickets térmicos de 2084", "Zulo y mag-lev: ambiente · Factura: Iñaki · Bono: Miren, en privado · Neuro-Ciclotox: Escena 1.2")}
</section>'''

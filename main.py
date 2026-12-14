import flet as ft
import json
from datetime import date

def hoy():
    return date.today().isoformat()

def fmt(m):
    try:
        m = float(m)
    except:
        return "$0"
    if m == int(m):
        return f"${m:,.0f}"
    return f"${m:,.2f}"

def fmt_input(m):
    try:
        m = float(m)
    except:
        return ""
    if m == int(m):
        return str(int(m))
    return f"{m:.2f}"

def num(v, defecto=0):
    try:
        s = str(v).strip().replace("$","").replace(" ","").replace("_","")
        if not s:
            return defecto
        # Si tiene punto Y coma, el ultimo es el decimal
        if "." in s and "," in s:
            if s.rfind(",") > s.rfind("."):
                # 2.093,50 -> 2093.50
                s = s.replace(".","").replace(",",".")
            else:
                # 2,093.50 -> 2093.50
                s = s.replace(",","")
        elif "," in s:
            partes = s.split(",")
            # 2,093 -> miles, 2093,50 -> decimal
            if len(partes) == 2 and len(partes[1]) == 3 and len(partes[0]) <= 3:
                s = s.replace(",","")
            else:
                s = s.replace(",",".")
        elif "." in s:
            partes = s.split(".")
            # 2.093 -> 2093 (punto de miles mexicano), 2093.50 -> decimal
            if len(partes) == 2 and len(partes[1]) == 3 and len(partes[0]) <= 3 and len(partes[0]) >= 1:
                # Si es como 2.093 o 50.500, es miles
                # Pero si es 50.50 no entra aqui porque son 2 digitos
                s = s.replace(".","")
            # si no, se deja como decimal normal
        return float(s)
    except:
        return defecto

def main(page: ft.Page):
    page.title = "Trabajos Generales"
    page.bgcolor = "#0F172A"
    page.scroll = "auto"
    page.padding = 16

    def cargar_datos():
        try:
            v = page.client_storage.get("trabajosV1")
            if v:
                return json.loads(v)
        except:
            pass
        return []
    def guardar_datos():
        try:
            page.client_storage.set("trabajosV1", json.dumps(chambas))
        except:
            pass

    chambas = cargar_datos()
    if not chambas:
        chambas = [{"nombre":"Chamba 1","cliente":"","cot":0,"pct":30,"fCot":"","fAnt":"","ant":0,"gastos":[],"abonos":[],"terminada":False,"fechaFin":""}]
    idx = [0]
    def cur():
        return chambas[idx[0]]

    def btn(texto, color, accion):
        return ft.Container(
            content=ft.Text(texto, color="white", weight="bold", size=16, text_align="center"),
            bgcolor=color, border_radius=12, padding=14,
            on_click=accion, ink=True,
        )
    def mini(texto, accion, color="#334155"):
        return ft.Container(
            content=ft.Text(texto, color="white", weight="bold", size=13),
            bgcolor=color, border_radius=8, padding=8, on_click=accion, ink=True,
        )
    def titulo(t):
        return ft.Text(t, size=13, color="#94A3B8", weight="bold")
    def campo(titulo_txt, valor=""):
        tf = ft.TextField(
            hint_text=titulo_txt, value=str(valor or ""),
            bgcolor="white", color="black",
            border_radius=10, content_padding=12,
        )
        return ft.Column([titulo(titulo_txt), tf], spacing=4, tight=True)
    def card(contenido, color="#1E293B"):
        return ft.Container(content=ft.Column(contenido, spacing=10), bgcolor=color, border_radius=16, padding=16)
    def box(contenido):
        return ft.Container(content=ft.Column(contenido, spacing=4), bgcolor="#0F172A", border_radius=10, padding=10)

    f_cliente = campo("Cliente / Trabajo")
    f_fCot = campo("Fecha cotización")
    f_cot = campo("Cotización total $")
    f_pct = campo("MI % DE GANANCIA")
    f_fAnt = campo("Fecha anticipo")
    f_ant = campo("Anticipo $")
    f_abFecha = campo("Fecha abono")
    f_abDesc = campo("Descripción abono")
    f_abMonto = campo("Monto $")
    f_gFecha = campo("Fecha gasto")
    f_gDesc = campo("Ej: Pintura")
    f_gMonto = campo("Monto estimado $")
    rep_desde = campo("De fecha")
    rep_hasta = campo("A fecha")

    gan_periodo = ft.Text("$0", size=24, color="#22C55E", weight="bold")
    det_periodo = ft.Text("", size=12, color="#94A3B8")
    gan_anio = ft.Text("$0", size=24, color="#22C55E", weight="bold")
    det_anio = ft.Text("", size=12, color="#94A3B8")
    lista_chambas = ft.Row(wrap=True, spacing=6)
    gan_total = ft.Text("$0", color="#22C55E", weight="bold")
    pres_gastar = ft.Text("$0", color="#38BDF8", weight="bold")
    estado_txt = ft.Text("", weight="bold", color="white")
    tot_ab = ft.Text("$0", color="white", weight="bold")
    deben = ft.Text("$0", color="#FBBF24", weight="bold")
    gan_apart = ft.Text("$0", color="#22C55E", weight="bold")
    para_gastar = ft.Text("$0", color="#38BDF8", weight="bold")
    tot_est = ft.Text("$0", weight="bold", color="white")
    tot_comp = ft.Text("$0", color="#EF4444", weight="bold")
    tot_falta = ft.Text("$0", color="#EAB308", weight="bold")
    en_mano = ft.Text("$0", size=32, weight="bold", color="#22C55E")
    alerta_txt = ft.Text("", weight="bold", color="white", text_align="center")
    alerta = ft.Container(content=alerta_txt, bgcolor="#14532D", border_radius=10, padding=10)
    detalle_caja = ft.Text("", size=12, color="#94A3B8", text_align="center")
    gan_real = ft.Text("$0", size=32, color="#22C55E", weight="bold")
    porc_real = ft.Text("0% de ganancia real", size=18, weight="bold", color="white")
    resumen = ft.Text("", size=12, color="#94A3B8", text_align="center")
    lista_gastos = ft.Column(spacing=6)
    lista_abonos = ft.Column(spacing=6)
    aviso_editar_gasto = ft.Text("", size=12, color="#FBBF24", weight="bold")
    aviso_editar_abono = ft.Text("", size=12, color="#FBBF24", weight="bold")

    def guardar_campos():
        c = cur()
        c["cliente"] = f_cliente.controls[1].value
        c["cot"] = num(f_cot.controls[1].value, 0)
        c["pct"] = num(f_pct.controls[1].value, 30)
        c["fCot"] = f_fCot.controls[1].value
        c["fAnt"] = f_fAnt.controls[1].value
        c["ant"] = num(f_ant.controls[1].value, 0)
        guardar_datos()
    def cargar():
        c = cur()
        f_cliente.controls[1].value = c["cliente"]
        f_cot.controls[1].value = fmt_input(c["cot"]) if c["cot"] else ""
        f_pct.controls[1].value = fmt_input(c["pct"])
        f_fCot.controls[1].value = c["fCot"]
        f_fAnt.controls[1].value = c["fAnt"]
        f_ant.controls[1].value = fmt_input(c["ant"]) if c["ant"] else ""
        calc()
        page.update()

    def calc(e=None):
        guardar_campos()
        c = cur()
        cot = c["cot"]; p = c["pct"]/100; ant = c["ant"]
        est = sum(g["m"] for g in c["gastos"])
        comp = sum(g["m"] for g in c["gastos"] if g["comprado"])
        falta = est-comp
        ta = ant + sum(a["m"] for a in c["abonos"])
        ganT = cot*p; pres = cot-ganT
        ganAp = ta*p; para = ta-ganAp
        ganR = cot-comp; porc = round(ganR/cot*100, 2) if cot else 0
        enM = para-comp
        gan_total.value = fmt(ganT); pres_gastar.value = fmt(pres)
        estado_txt.value = f"TERMINADA el {c['fechaFin']}" if c["terminada"] else "EN CURSO"
        tot_ab.value = fmt(ta); deben.value = fmt(cot-ta)
        gan_apart.value = fmt(ganAp); para_gastar.value = fmt(para)
        tot_est.value = fmt(est); tot_comp.value = fmt(comp); tot_falta.value = fmt(falta)
        en_mano.value = fmt(enM); gan_real.value = fmt(ganR); porc_real.value = f"{porc}% de ganancia real"
        resumen.value = f"Cotizado {fmt(cot)} - Ya comprado {fmt(comp)} = Si terminas hoy ganas {fmt(ganR)}"
        detalle_caja.value = f"Para gastar tienes {fmt(para)} - Ya compraste {fmt(comp)} = Te queda {fmt(enM)}. Te falta por comprar {fmt(falta)}. Tu ganancia apartada {fmt(ganAp)} NO se toca."
        if enM < 0:
            en_mano.color = "#EF4444"; alerta.bgcolor = "#450A0A"; alerta_txt.value = "YA TE ACABASTE LO PARA GASTAR - PIDE ABONO YA"
        elif para>0 and enM <= para*0.2:
            en_mano.color = "#EAB308"; alerta.bgcolor = "#422006"; alerta_txt.value = "TE QUEDA POCO PARA GASTAR - YA PIDE ABONO"
        else:
            en_mano.color = "#22C55E"; alerta.bgcolor = "#14532D"; alerta_txt.value = "TIENES LANA PARA SEGUIR JALANDO"
        desde = rep_desde.controls[1].value; hasta = rep_hasta.controls[1].value
        anio = date.today().year; totP=0; cntP=0; totA=0; cntA=0
        for ch in chambas:
            if not ch["terminada"]: continue
            f = ch["fechaFin"] or ch["fCot"]
            if not f: continue
            g = (ch["cot"] or 0) - sum(x["m"] for x in ch["gastos"] if x["comprado"])
            if f.startswith(str(anio)): totA+=g; cntA+=1
            if desde and hasta and desde <= f <= hasta: totP+=g; cntP+=1
        gan_periodo.value = fmt(totP) if desde and hasta else "Elige fechas arriba"
        det_periodo.value = f"{cntP} chambas terminadas del {desde} al {hasta}" if desde and hasta else ""
        gan_anio.value = fmt(totA); det_anio.value = f"{cntA} chambas terminadas en {anio}"
        lista_chambas.controls.clear()
        for i,ch in enumerate(chambas):
            cc = sum(g["m"] for g in ch["gastos"] if g["comprado"])
            ta2 = ch["ant"]+sum(a["m"] for a in ch["abonos"])
            par = ta2 - ta2*(ch["pct"]/100); queda = par-cc
            col = "#22C55E" if i==idx[0] else "#334155"
            def cambiar(e, ii=i): idx[0]=ii; cargar()
            lista_chambas.controls.append(ft.Container(content=ft.Text(f"{ch['cliente'] or ch['nombre']} - {fmt(queda)} para gastar", color="white"), bgcolor=col, border_radius=10, padding=10, on_click=cambiar, ink=True))
        lista_gastos.controls.clear()
        for i,g in enumerate(c["gastos"]):
            def tog(e, ii=i):
                gg=c["gastos"][ii]; gg["comprado"]=not gg["comprado"]; calc()
            def borrar(e, ii=i): c["gastos"].pop(ii); calc()
            def editar(e, ii=i):
                gg = c["gastos"].pop(ii)
                f_gFecha.controls[1].value = gg["f"]
                f_gDesc.controls[1].value = gg["d"]
                f_gMonto.controls[1].value = fmt_input(gg["m"])
                aviso_editar_gasto.value = f"EDITANDO: {gg['d']} - Corrige el monto arriba y vuelve a darle + Agregar"
                calc()
            lista_gastos.controls.append(ft.Container(content=ft.Column([
                ft.Row([
                    ft.Text(f"{g['f']} - {g['d']} {'COMPRADO' if g['comprado'] else 'ESTIMADO'}", color="white", expand=True),
                    ft.Text(fmt(g["m"]), weight="bold", color="white"),
                ]),
                ft.Row([
                    mini("Ya lo compre" if not g["comprado"] else "Regresar", tog, "#38BDF8"),
                    mini("Editar", editar, "#F59E0B"),
                    mini("X", borrar, "#EF4444"),
                ], spacing=6)
            ]), bgcolor="#0F172A", border_radius=10, padding=8))
        lista_abonos.controls.clear()
        for i,a in enumerate(c["abonos"]):
            def bor(e, ii=i): c["abonos"].pop(ii); calc()
            def editar_ab(e, ii=i):
                aa = c["abonos"].pop(ii)
                f_abFecha.controls[1].value = aa["f"]
                f_abDesc.controls[1].value = aa["d"]
                f_abMonto.controls[1].value = fmt_input(aa["m"])
                aviso_editar_abono.value = f"EDITANDO: {aa['d']} - Corrige arriba y vuelve a darle + Agregar abono"
                calc()
            lista_abonos.controls.append(ft.Container(content=ft.Column([
                ft.Row([
                    ft.Text(f"{a['f']} - {a['d']}", color="white", expand=True),
                    ft.Text(fmt(a["m"]), weight="bold", color="white"),
                ]),
                ft.Row([
                    mini("Editar", editar_ab, "#F59E0B"),
                    mini("X", bor, "#EF4444"),
                ], spacing=6)
            ]), bgcolor="#0F172A", border_radius=10, padding=8))
        guardar_datos(); page.update()

    def add_abono(e):
        m = num(f_abMonto.controls[1].value, 0)
        if not m: return
        cur()["abonos"].append({"d": f_abDesc.controls[1].value or "Abono", "m": m, "f": f_abFecha.controls[1].value or hoy()})
        f_abDesc.controls[1].value=""; f_abMonto.controls[1].value=""; aviso_editar_abono.value=""; calc()
    def add_gasto(e):
        m = num(f_gMonto.controls[1].value, 0)
        if not m or not f_gDesc.controls[1].value: return
        cur()["gastos"].append({"d": f_gDesc.controls[1].value, "m": m, "f": f_gFecha.controls[1].value or hoy(), "comprado": False})
        f_gDesc.controls[1].value=""; f_gMonto.controls[1].value=""; aviso_editar_gasto.value=""; calc()
    def nueva_chamba(e):
        guardar_campos(); chambas.append({"nombre":f"Chamba {len(chambas)+1}","cliente":"","cot":0,"pct":30,"fCot":"","fAnt":"","ant":0,"gastos":[],"abonos":[],"terminada":False,"fechaFin":""})
        idx[0]=len(chambas)-1; cargar()
    def terminar(e):
        c=cur(); c["terminada"]=not c["terminada"]; c["fechaFin"]=hoy() if c["terminada"] else ""; calc()
    def borrar(e):
        chambas.pop(idx[0])
        if not chambas: chambas.append({"nombre":"Chamba 1","cliente":"","cot":0,"pct":30,"fCot":"","fAnt":"","ant":0,"gastos":[],"abonos":[],"terminada":False,"fechaFin":""})
        idx[0]=0; cargar()
    for tf in [f_cliente,f_fCot,f_cot,f_pct,f_fAnt,f_ant,rep_desde,rep_hasta]:
        tf.controls[1].on_change = calc

    page.add(
        ft.Text("TRABAJOS GENERALES", size=20, weight="bold", color="white"),
        card([ft.Text("MIS GANANCIAS GENERALES", weight="bold", color="white"), rep_desde, rep_hasta,
              box([ft.Text("GANASTE EN ESE PERIODO", size=12, color="#94A3B8"), gan_periodo, det_periodo]),
              box([ft.Text(f"EN ESTE ANO {date.today().year} HAS GANADO", size=12, color="#94A3B8"), gan_anio, det_anio])], "#312E81"),
        card([ft.Text("ELIGE CHAMBA:", weight="bold", color="white"), lista_chambas, btn("+ AGREGAR OTRA CHAMBA", "#A855F7", nueva_chamba)]),
        card([f_cliente, f_fCot, f_cot, f_pct,
              box([ft.Row([ft.Text("Mi ganancia si termino: ", color="white"), gan_total]), ft.Row([ft.Text("Presupuesto para gastar: ", color="white"), pres_gastar]), ft.Row([ft.Text("Estado: ", color="white"), estado_txt]), btn("Cambiar a Terminada / En curso", "#22C55E", terminar)]),
              f_fAnt, f_ant,
              ft.Row([ft.Text("Total cobrado: ", color="#94A3B8"), tot_ab, ft.Text("  Te deben: ", color="#94A3B8"), deben]),
              box([ft.Row([ft.Text("Tu ganancia apartada: ", color="white"), gan_apart]), ft.Row([ft.Text("Para gastar: ", color="white"), para_gastar])])]),
        card([ft.Text("ABONOS", weight="bold", color="white"), aviso_editar_abono, f_abFecha, f_abDesc, f_abMonto, btn("+ Agregar abono", "#F59E0B", add_abono), lista_abonos]),
        card([ft.Text("LISTA DE MATERIAL / GASTOS", weight="bold", color="white"), ft.Text("ESTIMADO = para cotizar, no te lo descuenta. COMPRADO = ya lo compraste, ya te lo descuenta.", size=12, color="#94A3B8"), aviso_editar_gasto, f_gFecha, f_gDesc, f_gMonto, btn("+ Agregar a la lista (Estimado)", "#38BDF8", add_gasto),
              box([ft.Row([ft.Text("Total estimado: ", color="white"), tot_est, ft.Text("  Ya comprado: ", color="white"), tot_comp, ft.Text("  Falta: ", color="white"), tot_falta])]), lista_gastos]),
        card([ft.Text("DINERO PARA GASTAR QUE TE QUEDA", size=12, color="#94A3B8", text_align="center"), en_mano, alerta, detalle_caja, ft.Divider(), ft.Text("GANANCIA REAL SI TERMINAS HOY (Cotizacion - Lo comprado)", size=12, color="#94A3B8", text_align="center"), gan_real, porc_real, resumen]),
        btn("BORRAR ESTA CHAMBA", "#EF4444", borrar),
    )
    f_abFecha.controls[1].value = hoy(); f_gFecha.controls[1].value = hoy()
    rep_desde.controls[1].value = f"{date.today().year}-01-01"; rep_hasta.controls[1].value = hoy()
    cargar()

if __name__ == "__main__":
    if hasattr(ft, "run"):
        ft.run(main)
    elif hasattr(ft, "app"):
        ft.app(main)
    else:
        ft.main(main)

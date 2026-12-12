import flet as ft
import json, os, datetime

ARCHIVO = "chambas.json"

def num(s):
    try:
        s = str(s or "0").replace(",", "").replace("$", "").strip()
        if s == "" or s == "." or s == "-":
            return 0
        return int(float(s))
    except:
        return 0

def cargar():
    if os.path.exists(ARCHIVO):
        try:
            with open(ARCHIVO) as f:
                return json.load(f)
        except: pass
    return [{"nombre":"Chamba 1","cliente":"","cot":0,"pct":30,"fCot":"","fAnt":"","ant":0,"gastos":[],"abonos":[],"terminada":False,"fechaFin":""}]

def guardar(datos):
    with open(ARCHIVO,"w") as f:
        json.dump(datos,f)

def hoy():
    return datetime.date.today().isoformat()

def main(page: ft.Page):
    page.title = "Trabajos Generales"
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = ft.ScrollMode.AUTO
    page.padding = 12
    chambas = cargar()
    idx = [0]

    def cur():
        return chambas[idx[0]]

    def dinero(n):
        return f"${n:,.0f}"

    rep_desde = ft.TextField(label="De fecha", value=f"{datetime.date.today().year}-01-01")
    rep_hasta = ft.TextField(label="A fecha", value=hoy())
    gan_periodo = ft.Text("Elige fechas arriba", size=22, color="green", weight="bold")
    gan_anio = ft.Text("$0", size=22, color="green", weight="bold")
    det_periodo = ft.Text("", size=12, color="grey")
    det_anio = ft.Text("", size=12, color="grey")

    chips = ft.Row(wrap=True)
    cliente = ft.TextField(label="Cliente / Trabajo", hint_text="Ej: Don Juan - Pintar cuarto")
    f_cot = ft.TextField(label="Fecha cotización")
    cot = ft.TextField(label="Cotización total $", keyboard_type=ft.KeyboardType.NUMBER, value="0")
    pct = ft.TextField(label="MI % DE GANANCIA", keyboard_type=ft.KeyboardType.NUMBER, value="30")
    gan_total_txt = ft.Text("$0", color="green", weight="bold")
    pres_txt = ft.Text("$0", color="blue", weight="bold")
    estado_txt = ft.Text("EN CURSO", weight="bold")
    f_ant = ft.TextField(label="Fecha anticipo")
    ant = ft.TextField(label="Anticipo $", keyboard_type=ft.KeyboardType.NUMBER, value="0")
    tot_ab_txt = ft.Text("$0", weight="bold")
    deben_txt = ft.Text("$0", color="yellow", weight="bold")
    gan_apartada_txt = ft.Text("$0", color="green", weight="bold")
    para_gastar_txt = ft.Text("$0", color="blue", weight="bold")

    ab_fecha = ft.TextField(label="Fecha abono", value=hoy())
    ab_desc = ft.TextField(label="Ej: Abono 1")
    ab_monto = ft.TextField(label="Monto $", keyboard_type=ft.KeyboardType.NUMBER)
    lista_ab = ft.Column()

    g_fecha = ft.TextField(label="Fecha", value=hoy())
    g_desc = ft.TextField(label="Ej: Pintura")
    g_monto = ft.TextField(label="Monto estimado $", keyboard_type=ft.KeyboardType.NUMBER)
    lista_g = ft.Column()
    tot_est = ft.Text("$0", weight="bold")
    tot_comp = ft.Text("$0", color="red", weight="bold")
    tot_falta = ft.Text("$0", color="yellow", weight="bold")

    en_mano = ft.Text("$0", size=32, weight="bold")
    alerta = ft.Text("🟢 TIENES LANA PARA SEGUIR JALANDO", weight="bold")
    detalle_caja = ft.Text("", size=12)
    gan_real = ft.Text("$0", size=32, color="green", weight="bold")
    porc_real = ft.Text("0% de ganancia real", size=18)
    resumen = ft.Text("", size=12)

    def calc():
        c = cur()
        cot_v = num(cot.value); p = num(pct.value)/100
        ant_v = num(ant.value)
        est = sum(g["m"] for g in c["gastos"])
        comp = sum(g["m"] for g in c["gastos"] if g["comprado"])
        falta = est - comp
        ta = ant_v + sum(a["m"] for a in c["abonos"])
        gan_total = cot_v * p; pres = cot_v - gan_total
        gan_ap = ta * p; para = ta - gan_ap
        gan_r = cot_v - comp; porc = round(gan_r/cot_v*100) if cot_v else 0
        en_m = para - comp

        gan_total_txt.value = dinero(gan_total); pres_txt.value = dinero(pres)
        estado_txt.value = f"✅ TERMINADA el {c['fechaFin']}" if c["terminada"] else "🛠️ EN CURSO"
        tot_ab_txt.value = dinero(ta); deben_txt.value = dinero(cot_v - ta)
        gan_apartada_txt.value = dinero(gan_ap); para_gastar_txt.value = dinero(para)
        tot_est.value = dinero(est); tot_comp.value = dinero(comp); tot_falta.value = dinero(falta)
        en_mano.value = dinero(en_m); gan_real.value = dinero(gan_r); porc_real.value = f"{porc}% de ganancia real"
        resumen.value = f"Cotizado {dinero(cot_v)} - Ya comprado {dinero(comp)} = Si terminas hoy ganas {dinero(gan_r)}"
        detalle_caja.value = f"Para gastar {dinero(para)} - Ya compraste {dinero(comp)} = Te queda {dinero(en_m)}. Falta por comprar {dinero(falta)}. Tu ganancia apartada {dinero(gan_ap)} NO se toca."
        if en_m < 0:
            alerta.value = "🔴 YA TE ACABASTE LO PARA GASTAR - PIDE ABONO YA"; en_mano.color = "red"
        elif para > 0 and en_m <= para*0.2:
            alerta.value = "🟡 TE QUEDA POCO PARA GASTAR - YA PIDE ABONO"; en_mano.color = "yellow"
        else:
            alerta.value = "🟢 TIENES LANA PARA SEGUIR JALANDO"; en_mano.color = "green"

        anio = datetime.date.today().year
        tot_p = 0; cnt_p = 0; tot_a = 0; cnt_a = 0
        for ch in chambas:
            if not ch["terminada"]: continue
            f = ch["fechaFin"] or ch["fCot"]
            if not f: continue
            gan = (ch["cot"] or 0) - sum(g["m"] for g in ch["gastos"] if g["comprado"])
            if int(f[:4]) == anio: tot_a += gan; cnt_a += 1
            if rep_desde.value and rep_hasta.value and rep_desde.value <= f <= rep_hasta.value:
                tot_p += gan; cnt_p += 1
        gan_anio.value = dinero(tot_a); det_anio.value = f"{cnt_a} chambas terminadas en {anio}"
        if rep_desde.value and rep_hasta.value:
            gan_periodo.value = dinero(tot_p); det_periodo.value = f"{cnt_p} chambas del {rep_desde.value} al {rep_hasta.value}"
        guardar(chambas); page.update()

    def guardar_actual():
        c = cur()
        c["cliente"] = cliente.value; c["cot"] = num(cot.value); c["pct"] = num(pct.value)
        c["fCot"] = f_cot.value or ""; c["fAnt"] = f_ant.value or ""; c["ant"] = num(ant.value)

    def render_chips():
        chips.controls.clear()
        for i, ch in enumerate(chambas):
            comp = sum(g["m"] for g in ch["gastos"] if g["comprado"])
            ta = ch["ant"] + sum(a["m"] for a in ch["abonos"])
            para = ta - ta*(ch["pct"]/100); queda = para - comp
            color = "red" if queda < 0 else "yellow" if para>0 and queda<=para*0.2 else "green"
            def on_click(e, i=i):
                guardar_actual(); idx[0]=i; cargar_actual()
            chips.controls.append(ft.Button(f"{ch['cliente'] or ch['nombre']} {'✅' if ch['terminada'] else ''} - {dinero(queda)}", bgcolor=color if i==idx[0] else None, on_click=on_click))
        page.update()

    def render_listas():
        c = cur()
        lista_ab.controls.clear()
        for i,a in enumerate(c["abonos"]):
            def borrar(e,i=i): c["abonos"].pop(i); render_listas(); calc()
            lista_ab.controls.append(ft.Container(
                content=ft.Column([
                    ft.Text(f"{a['f']} - {a['d']}", size=15),
                    ft.Text(dinero(a["m"]), weight="bold", size=16),
                    ft.Row([ft.IconButton(ft.Icons.DELETE, on_click=borrar)], wrap=True),
                ], spacing=2),
                padding=8, bgcolor="#222222", border_radius=8
            ))
        lista_g.controls.clear()
        for i,g in enumerate(c["gastos"]):
            def toggle(e,i=i):
                g2=c["gastos"][i]; g2["comprado"]=not g2["comprado"]; render_listas(); calc(); render_chips()
            def borrar2(e,i=i): c["gastos"].pop(i); render_listas(); calc()
            lista_g.controls.append(ft.Container(
                content=ft.Column([
                    ft.Text(f"{g['f']} - {g['d']}", size=15),
                    ft.Text(f"{'✅ COMPRADO' if g['comprado'] else '⏳ ESTIMADO'} - {dinero(g['m'])}", weight="bold", size=16),
                    ft.Row([
                        ft.Button("✅ Ya lo compré" if not g["comprado"] else "↩ Regresar", on_click=toggle),
                        ft.IconButton(ft.Icons.DELETE, on_click=borrar2),
                    ], wrap=True),
                ], spacing=2),
                padding=8, bgcolor="#222222", border_radius=8
            ))
        page.update()

    def cargar_actual():
        c = cur()
        cliente.value=c["cliente"]; cot.value=str(c["cot"]); pct.value=str(c["pct"]); f_cot.value=c["fCot"]; f_ant.value=c["fAnt"]; ant.value=str(c["ant"])
        render_chips(); render_listas(); calc()

    def on_change(e):
        guardar_actual(); calc(); render_chips()
    for t in [cliente, cot, pct, f_cot, f_ant, ant, rep_desde, rep_hasta]:
        t.on_change = on_change

    def nueva_chamba(e):
        guardar_actual(); chambas.append({"nombre":f"Chamba {len(chambas)+1}","cliente":"","cot":0,"pct":30,"fCot":"","fAnt":"","ant":0,"gastos":[],"abonos":[],"terminada":False,"fechaFin":""})
        idx[0]=len(chambas)-1; guardar(chambas); cargar_actual()
    def toggle_terminar(e):
        c=cur(); c["terminada"]=not c["terminada"]; c["fechaFin"]=hoy() if c["terminada"] else ""; calc(); render_chips()
    def add_abono(e):
        if not ab_monto.value: return
        cur()["abonos"].append({"d":ab_desc.value or "Abono","m":num(ab_monto.value),"f":ab_fecha.value or hoy()})
        ab_desc.value=""; ab_monto.value=""; render_listas(); calc()
    def add_gasto(e):
        if not g_desc.value or not g_monto.value: return
        cur()["gastos"].append({"d":g_desc.value,"m":num(g_monto.value),"f":g_fecha.value or hoy(),"comprado":False})
        g_desc.value=""; g_monto.value=""; render_listas(); calc()
    def borrar_chamba(e):
        chambas.pop(idx[0])
        if not chambas: chambas.append({"nombre":"Chamba 1","cliente":"","cot":0,"pct":30,"fCot":"","fAnt":"","ant":0,"gastos":[],"abonos":[],"terminada":False,"fechaFin":""})
        idx[0]=0; cargar_actual()

    page.add(
        ft.Text("TRABAJOS GENERALES", size=20, weight="bold"),
        ft.Card(ft.Container(ft.Column([ft.Text("💰 MIS GANANCIAS GENERALES", weight="bold"), rep_desde, rep_hasta, ft.Text("GANASTE EN ESE PERIODO"), gan_periodo, det_periodo, ft.Text("EN ESTE AÑO 2026 HAS GANADO"), gan_anio, det_anio]), padding=12)),
        ft.Card(ft.Container(ft.Column([ft.Text("ELIGE CHAMBA:", weight="bold"), chips, ft.Button("+ AGREGAR OTRA CHAMBA", bgcolor="purple", color="white", on_click=nueva_chamba)]), padding=12)),
        ft.Card(ft.Container(ft.Column([cliente, f_cot, cot, pct, ft.Text("Mi ganancia si termino:"), gan_total_txt, ft.Text("Presupuesto para gastar:"), pres_txt, ft.Row([ft.Text("Estado:"), estado_txt], wrap=True), ft.Button("Cambiar a Terminada / En curso", on_click=toggle_terminar), f_ant, ant, ft.Text("Total cobrado:"), tot_ab_txt, ft.Text("Te deben:"), deben_txt, ft.Text("Tu ganancia apartada:"), gan_apartada_txt, ft.Text("Para gastar:"), para_gastar_txt]), padding=12)),
        ft.Card(ft.Container(ft.Column([ft.Text("ABONOS", weight="bold"), ab_fecha, ab_desc, ab_monto, ft.Button("+ Agregar abono", bgcolor="orange", on_click=add_abono), lista_ab]), padding=12)),
        ft.Card(ft.Container(ft.Column([ft.Text("LISTA DE MATERIAL / GASTOS", weight="bold"), ft.Text("ESTIMADO = para cotizar, no te lo descuenta. COMPRADO = ya lo compraste, ya te lo descuenta.", size=12), g_fecha, g_desc, g_monto, ft.Button("+ Agregar a la lista (Estimado)", bgcolor="blue", on_click=add_gasto), ft.Column([ft.Text("Total estimado:"), tot_est, ft.Text("Ya comprado:"), tot_comp, ft.Text("Falta:"), tot_falta]), lista_g]), padding=12)),
        ft.Card(ft.Container(ft.Column([ft.Text("DINERO PARA GASTAR QUE TE QUEDA"), en_mano, alerta, detalle_caja, ft.Text("GANANCIA REAL SI TERMINAS HOY"), gan_real, porc_real, resumen]), padding=12)),
        ft.Button("🗑 BORRAR ESTA CHAMBA", bgcolor="red", color="white", on_click=borrar_chamba),
    )
    cargar_actual()

ft.run(main)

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
    page.bgcolor = "#0F1115"
    page.scroll = ft.ScrollMode.AUTO
    page.padding = 12
    chambas = cargar()
    idx = [0]
    edit_g = [-1]
    edit_a = [-1]

    def cur(): return chambas[idx[0]]
    def dinero(n): return f"${n:,.0f}"

    rep_desde = ft.TextField(label="De fecha", value=f"{datetime.date.today().year}-01-01", bgcolor="white", color="black")
    rep_hasta = ft.TextField(label="A fecha", value=hoy(), bgcolor="white", color="black")
    gan_periodo = ft.Text("Elige fechas arriba", size=24, color="white", weight="bold")
    gan_anio = ft.Text("$0", size=24, color="white", weight="bold")
    det_periodo = ft.Text("", size=12, color="white")
    det_anio = ft.Text("", size=12, color="white")

    chips = ft.Row(wrap=True)
    cliente = ft.TextField(label="Cliente / Trabajo", bgcolor="white", color="black")
    f_cot = ft.TextField(label="Fecha cotización", bgcolor="white", color="black")
    cot = ft.TextField(label="Cotización total $", keyboard_type=ft.KeyboardType.NUMBER, value="0", bgcolor="white", color="black")
    pct = ft.TextField(label="MI % DE GANANCIA", keyboard_type=ft.KeyboardType.NUMBER, value="30", bgcolor="white", color="black")
    gan_total_txt = ft.Text("$0", color="white", weight="bold", size=20)
    pres_txt = ft.Text("$0", color="white", weight="bold", size=20)
    estado_txt = ft.Text("EN CURSO", weight="bold", color="white")
    f_ant = ft.TextField(label="Fecha anticipo", bgcolor="white", color="black")
    ant = ft.TextField(label="Anticipo $", keyboard_type=ft.KeyboardType.NUMBER, value="0", bgcolor="white", color="black")
    tot_ab_txt = ft.Text("$0", weight="bold", color="white", size=18)
    deben_txt = ft.Text("$0", color="white", weight="bold", size=18)
    gan_apartada_txt = ft.Text("$0", color="white", weight="bold", size=18)
    para_gastar_txt = ft.Text("$0", color="white", weight="bold", size=18)

    ab_fecha = ft.TextField(label="Fecha abono", value=hoy(), bgcolor="white", color="black")
    ab_desc = ft.TextField(label="Ej: Abono 1", bgcolor="white", color="black")
    ab_monto = ft.TextField(label="Monto $", keyboard_type=ft.KeyboardType.NUMBER, bgcolor="white", color="black")
    btn_abono = ft.Button("+ Agregar abono", bgcolor="white", color="black")
    lista_ab = ft.Column()

    g_fecha = ft.TextField(label="Fecha", value=hoy(), bgcolor="white", color="black")
    g_desc = ft.TextField(label="Ej: Pintura", bgcolor="white", color="black")
    g_monto = ft.TextField(label="Monto estimado $", keyboard_type=ft.KeyboardType.NUMBER, bgcolor="white", color="black")
    btn_gasto = ft.Button("+ Agregar a la lista (Estimado)", bgcolor="white", color="black")
    lista_g = ft.Column()
    tot_est = ft.Text("$0", weight="bold", color="white")
    tot_comp = ft.Text("$0", color="white", weight="bold")
    tot_falta = ft.Text("$0", color="white", weight="bold")

    en_mano = ft.Text("$0", size=36, weight="bold", color="white")
    alerta = ft.Text("🟢 TIENES LANA", weight="bold", color="white", size=16)
    detalle_caja = ft.Text("", size=13, color="white")
    gan_real = ft.Text("$0", size=36, color="white", weight="bold")
    porc_real = ft.Text("0% de ganancia real", size=18, color="white")
    resumen = ft.Text("", size=13, color="white")

    def caja(titulo, color, controles):
        return ft.Container(content=ft.Column([ft.Text(titulo, size=18, weight="bold", color="white")] + controles, spacing=8), bgcolor=color, padding=14, border_radius=14)

    def calc():
        c = cur()
        cot_v = num(cot.value); p = num(pct.value)/100; ant_v = num(ant.value)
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
        alerta.value = "🔴 YA TE ACABASTE LO PARA GASTAR - PIDE ABONO YA" if en_m < 0 else "🟡 TE QUEDA POCO - YA PIDE ABONO" if para > 0 and en_m <= para*0.2 else "🟢 TIENES LANA PARA SEGUIR JALANDO"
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
            color = "#D32F2F" if queda < 0 else "#FFA000" if para>0 and queda<=para*0.2 else "#2E7D32"
            def on_click(e, i=i): guardar_actual(); idx[0]=i; cargar_actual()
            chips.controls.append(ft.Button(f"{ch['cliente'] or ch['nombre']} {'✅' if ch['terminada'] else ''} - {dinero(queda)}", bgcolor=color if i==idx[0] else "#424242", color="white", on_click=on_click))
        page.update()

    def render_listas():
        c = cur()
        lista_ab.controls.clear()
        for i,a in enumerate(c["abonos"]):
            def borrar(e,i=i): c["abonos"].pop(i); render_listas(); calc()
            def editar(e,i=i):
                aa = c["abonos"][i]
                ab_desc.value = aa["d"]; ab_monto.value = str(aa["m"]); ab_fecha.value = aa["f"]
                edit_a[0]=i; btn_abono.text="💾 Guardar cambio de abono"; page.update()
            lista_ab.controls.append(ft.Container(content=ft.Column([
                ft.Text(f"Fecha: {a['f']}", size=13, color="white"),
                ft.Text(f"{a['d']}", size=16, color="white", weight="bold"),
                ft.Text(dinero(a["m"]), weight="bold", size=18, color="white"),
                ft.Row([ft.Button("✏️ Editar", bgcolor="white", color="black", on_click=editar), ft.IconButton(ft.Icons.DELETE, icon_color="white", on_click=borrar)], wrap=True),
            ], spacing=2), padding=10, bgcolor="#5D4037", border_radius=10))
        lista_g.controls.clear()
        for i,g in enumerate(c["gastos"]):
            def toggle(e,i=i):
                g2=c["gastos"][i]; g2["comprado"]=not g2["comprado"]; render_listas(); calc(); render_chips()
            def borrar2(e,i=i): c["gastos"].pop(i); render_listas(); calc()
            def editar2(e,i=i):
                gg = c["gastos"][i]
                g_desc.value = gg["d"]; g_monto.value = str(gg["m"]); g_fecha.value = gg["f"]
                edit_g[0]=i; btn_gasto.text="💾 Guardar cambio de material"; page.update()
            bg = "#1B5E20" if g["comprado"] else "#6A1B9A"
            lista_g.controls.append(ft.Container(content=ft.Column([
                ft.Text(f"Fecha: {g['f']}", size=13, color="white"),
                ft.Text(f"{g['d']}", size=16, color="white", weight="bold"),
                ft.Text(f"{'✅ COMPRADO' if g['comprado'] else '⏳ ESTIMADO'}", size=13, color="white"),
                ft.Text(dinero(g["m"]), weight="bold", size=18, color="white"),
                ft.Button("✅ Ya lo compré" if not g["comprado"] else "↩ Regresar", bgcolor="white", color="black", on_click=toggle),
                ft.Row([ft.Button("✏️ Editar", bgcolor="white", color="black", on_click=editar2), ft.IconButton(ft.Icons.DELETE, icon_color="white", on_click=borrar2)], wrap=True),
            ], spacing=2), padding=10, bgcolor=bg, border_radius=10))
        page.update()

    def cargar_actual():
        c = cur()
        cliente.value=c["cliente"]; cot.value=str(c["cot"]); pct.value=str(c["pct"]); f_cot.value=c["fCot"]; f_ant.value=c["fAnt"]; ant.value=str(c["ant"])
        edit_g[0]=-1; edit_a[0]=-1
        btn_gasto.text="+ Agregar a la lista (Estimado)"; btn_abono.text="+ Agregar abono"
        render_chips(); render_listas(); calc()

    def on_change(e): guardar_actual(); calc(); render_chips()
    for t in [cliente, cot, pct, f_cot, f_ant, ant, rep_desde, rep_hasta]:
        t.on_change = on_change

    def nueva_chamba(e):
        guardar_actual(); chambas.append({"nombre":f"Chamba {len(chambas)+1}","cliente":"","cot":0,"pct":30,"fCot":"","fAnt":"","ant":0,"gastos":[],"abonos":[],"terminada":False,"fechaFin":""})
        idx[0]=len(chambas)-1; guardar(chambas); cargar_actual()
    def toggle_terminar(e):
        c=cur(); c["terminada"]=not c["terminada"]; c["fechaFin"]=hoy() if c["terminada"] else ""; calc(); render_chips()
    def add_abono(e):
        if not ab_monto.value: return
        if edit_a[0] >= 0:
            cur()["abonos"][edit_a[0]] = {"d":ab_desc.value or "Abono","m":num(ab_monto.value),"f":ab_fecha.value or hoy()}
            edit_a[0]=-1; btn_abono.text="+ Agregar abono"
        else:
            cur()["abonos"].append({"d":ab_desc.value or "Abono","m":num(ab_monto.value),"f":ab_fecha.value or hoy()})
        ab_desc.value=""; ab_monto.value=""; render_listas(); calc()
    def add_gasto(e):
        if not g_desc.value or not g_monto.value: return
        if edit_g[0] >= 0:
            old = cur()["gastos"][edit_g[0]]
            cur()["gastos"][edit_g[0]] = {"d":g_desc.value,"m":num(g_monto.value),"f":g_fecha.value or hoy(),"comprado":old["comprado"]}
            edit_g[0]=-1; btn_gasto.text="+ Agregar a la lista (Estimado)"
        else:
            cur()["gastos"].append({"d":g_desc.value,"m":num(g_monto.value),"f":g_fecha.value or hoy(),"comprado":False})
        g_desc.value=""; g_monto.value=""; render_listas(); calc()
    btn_abono.on_click = add_abono
    btn_gasto.on_click = add_gasto

    def borrar_chamba(e):
        chambas.pop(idx[0])
        if not chambas: chambas.append({"nombre":"Chamba 1","cliente":"","cot":0,"pct":30,"fCot":"","fAnt":"","ant":0,"gastos":[],"abonos":[],"terminada":False,"fechaFin":""})
        idx[0]=0; cargar_actual()

    page.add(
        ft.Text("🔨 TRABAJOS GENERALES", size=24, weight="bold", color="white", text_align="center"),
        caja("💰 MIS GANANCIAS GENERALES", "#2E7D32", [rep_desde, rep_hasta, ft.Text("GANASTE EN ESE PERIODO", color="white", weight="bold"), gan_periodo, det_periodo, ft.Text("EN ESTE AÑO 2026 HAS GANADO", color="white", weight="bold"), gan_anio, det_anio]),
        caja("📋 ELIGE CHAMBA", "#6A1B9A", [chips, ft.Button("+ AGREGAR OTRA CHAMBA", bgcolor="white", color="black", on_click=nueva_chamba)]),
        caja("📝 DATOS DE LA CHAMBA", "#1565C0", [cliente, f_cot, cot, pct, ft.Text("Mi ganancia si termino:", color="white", weight="bold"), gan_total_txt, ft.Text("Presupuesto para gastar:", color="white", weight="bold"), pres_txt, estado_txt, ft.Button("Cambiar a Terminada / En curso", bgcolor="white", color="black", on_click=toggle_terminar), f_ant, ant, ft.Text("Total cobrado:", color="white", weight="bold"), tot_ab_txt, ft.Text("Te deben:", color="white", weight="bold"), deben_txt, ft.Text("Tu ganancia apartada:", color="white", weight="bold"), gan_apartada_txt, ft.Text("Para gastar:", color="white", weight="bold"), para_gastar_txt]),
        caja("💵 ABONOS", "#EF6C00", [ab_fecha, ab_desc, ab_monto, btn_abono, lista_ab]),
        caja("🧱 LISTA DE MATERIAL / GASTOS", "#C62828", [ft.Text("ESTIMADO = para cotizar, no te lo descuenta. COMPRADO = ya lo compraste, ya te lo descuenta.", size=12, color="white"), g_fecha, g_desc, g_monto, btn_gasto, ft.Text("Total estimado:", color="white"), tot_est, ft.Text("Ya comprado:", color="white"), tot_comp, ft.Text("Falta:", color="white"), tot_falta, lista_g]),
        caja("💸 DINERO QUE TE QUEDA", "#00897B", [en_mano, alerta, detalle_caja, ft.Text("GANANCIA REAL SI TERMINAS HOY", color="white", weight="bold"), gan_real, porc_real, resumen]),
        ft.Button("🗑 BORRAR ESTA CHAMBA", bgcolor="#B71C1C", color="white", on_click=borrar_chamba),
    )
    cargar_actual()

ft.run(main)

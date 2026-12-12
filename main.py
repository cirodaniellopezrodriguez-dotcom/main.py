import flet as ft

def main(page: ft.Page):
    page.title = "Trabajos Generales"
    page.scroll = "auto"
    page.theme_mode = ft.ThemeMode.DARK

    datos = page.client_storage.get("trabajos")
    if not datos:
        datos = [
            {"nombre": "arq Alejandro / SRS / espiroducto", "cot": 0, "pct": 30, "ant": 0, "gastos": [], "abonos": []},
            {"nombre": "Mario / dominos pizza", "cot": 0, "pct": 30, "ant": 0, "gastos": [], "abonos": []},
        ]
        page.client_storage.set("trabajos", datos)

    idx = [0]
    def cur(): return datos[idx[0]]
    def guardar():
        if datos: page.client_storage.set("trabajos", datos)

    cliente = ft.TextField(label="Cliente / Trabajo", value=cur()["nombre"])
    cot = ft.TextField(label="Cotización $", value=str(cur()["cot"]), keyboard_type=ft.KeyboardType.NUMBER)
    pct = ft.TextField(label="Mi %", value="30", keyboard_type=ft.KeyboardType.NUMBER)
    ant = ft.TextField(label="Anticipo $", value="0", keyboard_type=ft.KeyboardType.NUMBER)
    d_gasto = ft.TextField(label="Gasto / Material")
    m_gasto = ft.TextField(label="Monto $", keyboard_type=ft.KeyboardType.NUMBER)
    d_abono = ft.TextField(label="Abono")
    m_abono = ft.TextField(label="Monto abono $", keyboard_type=ft.KeyboardType.NUMBER)
    txt_queda = ft.Text("TE QUEDA: $0", size=24, weight="bold", color="green")
    txt_gan = ft.Text("Ganancia: $0", size=18, weight="bold", color="green")
    lista_g = ft.Column()
    lista_c = ft.Row(wrap=True)

    def calc(e=None):
        c = cur()
        try: c["cot"] = float(cot.value or 0)
        except: c["cot"] = 0
        try: c["pct"] = float(pct.value or 30)
        except: c["pct"] = 30
        try: c["ant"] = float(ant.value or 0)
        except: c["ant"] = 0
        c["nombre"] = cliente.value
        comp = sum(g["m"] for g in c["gastos"] if g["comprado"])
        ta = c["ant"] + sum(a["m"] for a in c["abonos"])
        para = ta - ta * (c["pct"]/100)
        queda = para - comp
        txt_queda.value = f"TE QUEDA PARA GASTAR: ${queda:,.0f}"
        txt_queda.color = "red" if queda < 0 else "green"
        txt_gan.value = f"Ganancia si terminas: ${c['cot']*(c['pct']/100):,.0f} | Real hoy: ${c['cot']-comp:,.0f}"
        lista_g.controls.clear()
        for i, g in enumerate(c["gastos"]):
            lista_g.controls.append(ft.Row([ft.Text(f"{g['d']} - ${g['m']:,.0f} {'✅' if g['comprado'] else 'ESTIMADO'}"), ft.ElevatedButton("Ya lo compré", on_click=lambda e, i=i: toggle(i)), ft.IconButton(ft.icons.DELETE, on_click=lambda e, i=i: borrar(i))]))
        guardar()
        page.update()

    def toggle(i):
        cur()["gastos"][i]["comprado"] = not cur()["gastos"][i]["comprado"]
        calc()
    def borrar(i):
        cur()["gastos"].pop(i)
        calc()
    def add_gasto(e):
        if not d_gasto.value or not m_gasto.value: return
        cur()["gastos"].append({"d": d_gasto.value, "m": float(m_gasto.value), "comprado": False})
        d_gasto.value = ""; m_gasto.value = ""
        calc()
    def add_abono(e):
        if not m_abono.value: return
        cur()["abonos"].append({"d": d_abono.value or "Abono", "m": float(m_abono.value)})
        d_abono.value = ""; m_abono.value = ""
        calc()
    def cambiar(i):
        idx[0] = i
        c = cur()
        cliente.value = c["nombre"]; cot.value = str(c["cot"]); pct.value = str(c["pct"]); ant.value = str(c["ant"])
        calc()
    def nueva(e):
        datos.append({"nombre": f"Chamba {len(datos)+1}", "cot": 0, "pct": 30, "ant": 0, "gastos": [], "abonos": []})
        idx[0] = len(datos)-1
        c = cur()
        cliente.value = c["nombre"]; cot.value = "0"; pct.value = "30"; ant.value = "0"
        dibujar(); calc()
    def dibujar():
        lista_c.controls.clear()
        for i, c in enumerate(datos):
            lista_c.controls.append(ft.ElevatedButton(c["nombre"], on_click=lambda e, i=i: cambiar(i)))
        page.update()

    dibujar()
    page.add(ft.Text("TRABAJOS GENERALES", size=22, weight="bold"), ft.Text("Elige chamba:"), lista_c, ft.ElevatedButton("+ AGREGAR CHAMBA", on_click=nueva, bgcolor="purple"), cliente, cot, pct, ant, txt_gan, txt_queda, ft.Divider(), ft.Text("ABONOS", weight="bold"), d_abono, m_abono, ft.ElevatedButton("+ Agregar abono", on_click=add_abono, bgcolor="orange"), ft.Divider(), ft.Text("GASTOS", weight="bold"), d_gasto, m_gasto, ft.ElevatedButton("+ Agregar gasto", on_click=add_gasto, bgcolor="blue"), lista_g)
    calc()

ft.app(target=main)

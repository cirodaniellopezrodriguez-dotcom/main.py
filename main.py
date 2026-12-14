import flet as ft
import json
import os
from datetime import date


def hoy():
    return date.today().isoformat()


def fmt(m):
    try:
        m = float(m)
    except Exception:
        return "$0"
    if m == int(m):
        return f"${m:,.0f}"
    return f"${m:,.2f}"


def fmt_input(m):
    try:
        m = float(m)
    except Exception:
        return ""
    if m == int(m):
        return str(int(m))
    return f"{m:.2f}"


def num(v, defecto=0):
    try:
        s = str(v).strip().replace("$", "").replace(" ", "").replace("_", "")
        if not s:
            return defecto
        if "." in s and "," in s:
            if s.rfind(",") > s.rfind("."):
                s = s.replace(".", "").replace(",", ".")
            else:
                s = s.replace(",", "")
        elif "," in s:
            partes = s.split(",")
            if len(partes) == 2 and len(partes[1]) == 3 and len(partes[0]) <= 3:
                s = s.replace(",", "")
            else:
                s = s.replace(",", ".")
        elif "." in s:
            partes = s.split(".")
            if len(partes) == 2 and len(partes[1]) == 3 and 1 <= len(partes[0]) <= 3:
                s = s.replace(".", "")
        return float(s)
    except Exception:
        return defecto


def chambas_iniciales():
    return [
        {
            "nombre": "Chamba 1",
            "cliente": "Arq Alejandro/SRS/ espiroducto",
            "cot": 65632.8,
            "pct": 30,
            "fCot": "10/11/2026",
            "fAnt": "02/12/2026",
            "ant": 46600,
            "gastos": [
                {"d": "Fabricación de espiroducto", "m": 12675.47, "f": "2026-12-11", "comprado": True},
                {"d": "Transporte tinypack", "m": 2093.38, "f": "2026-12-11", "comprado": True},
                {"d": "Gasolina", "m": 500, "f": "2026-12-11", "comprado": True},
                {"d": "Soporteria", "m": 2000, "f": "2026-12-11", "comprado": False},
                {"d": "Andamios", "m": 800, "f": "2026-12-11", "comprado": False},
                {"d": "Pijas", "m": 300, "f": "2026-12-11", "comprado": False},
                {"d": "Discos de corte", "m": 50, "f": "2026-12-11", "comprado": False},
                {"d": "Seguro social", "m": 2500, "f": "2026-12-11", "comprado": False},
                {"d": "Ayudante", "m": 2500, "f": "2026-12-11", "comprado": False},
                {"d": "Equipo de seguridad", "m": 3000, "f": "2026-12-11", "comprado": False},
            ],
            "abonos": [],
            "terminada": False,
            "fechaFin": "",
        },
        {
            "nombre": "Chamba 2",
            "cliente": "Dominos pizza",
            "cot": 48800,
            "pct": 30,
            "fCot": "10/11/2026",
            "fAnt": "22/11/2026",
            "ant": 35000,
            "gastos": [
                {"d": "Lamina galvanizada", "m": 7000, "f": "2026-12-11", "comprado": True},
                {"d": "Difusores", "m": 12600, "f": "2026-12-11", "comprado": True},
                {"d": "Flexibles", "m": 2500, "f": "2026-12-11", "comprado": True},
                {"d": "Sinchos", "m": 200, "f": "2026-12-11", "comprado": True},
                {"d": "Gasolina", "m": 500, "f": "2026-12-11", "comprado": True},
                {"d": "Fibra de vidrio", "m": 1450, "f": "2026-12-13", "comprado": True},
            ],
            "abonos": [],
            "terminada": False,
            "fechaFin": "",
        },
    ]


def chamba_vacia(numero=1):
    return {
        "nombre": f"Chamba {numero}",
        "cliente": "",
        "cot": 0,
        "pct": 30,
        "fCot": "",
        "fAnt": "",
        "ant": 0,
        "gastos": [],
        "abonos": [],
        "terminada": False,
        "fechaFin": "",
    }


def rutas_posibles_archivo():
    rutas = []
    for env_var in ("FLET_APP_STORAGE_DATA", "HOME", "TMPDIR", "TEMP"):
        base = os.environ.get(env_var)
        if base:
            rutas.append(os.path.join(base, "trabajos_respaldo.json"))
    rutas.append("/sdcard/Download/trabajos_respaldo.json")
    rutas.append("trabajos_respaldo.json")
    return rutas


def main(page: ft.Page):
    page.title = "Trabajos Generales"
    page.bgcolor = "#0F172A"
    page.scroll = "auto"
    page.padding = 16

    estado_guardado = ft.Text(
        "Verificando guardado...",
        size=11,
        color="#94A3B8",
    )

    def cargar_datos():
        for ruta in rutas_posibles_archivo():
            try:
                if ruta and os.path.exists(ruta):
                    with open(ruta, "r", encoding="utf-8") as f:
                        data = json.load(f)
                        if isinstance(data, list) and len(data) > 0:
                            return data
            except Exception:
                pass

        try:
            v = page.client_storage.get("trabajosV1")
            if v:
                data = json.loads(v) if isinstance(v, str) else v
                if isinstance(data, list) and len(data) > 0:
                    return data
        except Exception:
            pass

        return []

    def guardar_datos():
        payload = json.dumps(chambas, ensure_ascii=False, indent=2)
        guardado_ok = False

        for ruta in rutas_posibles_archivo():
            try:
                carpeta = os.path.dirname(ruta)
                if carpeta:
                    os.makedirs(carpeta, exist_ok=True)
                with open(ruta, "w", encoding="utf-8") as f:
                    f.write(payload)
                guardado_ok = True
                break
            except Exception:
                pass

        try:
            page.client_storage.set("trabajosV1", payload)
            guardado_ok = True
        except Exception:
            pass

        if guardado_ok:
            estado_guardado.value = f"Guardado automático activo ({hoy()})"
            estado_guardado.color = "#22C55E"
        else:
            estado_guardado.value = "Aviso al guardar en memoria"
            estado_guardado.color = "#F59E0B"

    chambas = cargar_datos()
    if not chambas:
        chambas = chambas_iniciales()
        guardar_datos()
    idx = [0]

    def cur():
        if idx[0] >= len(chambas):
            idx[0] = 0
        return chambas[idx[0]]

    def btn(texto, color, accion):
        return ft.Container(
            content=ft.Text(texto, color="white", weight="bold", size=16, text_align="center"),
            bgcolor=color,
            border_radius=12,
            padding=14,
            on_click=accion,
            ink=True,
        )

    def mini(texto, accion, color="#334155"):
        return ft.Container(
            content=ft.Text(texto, color="white", weight="bold", size=13),
            bgcolor=color,
            border_radius=8,
            padding=8,
            on_click=accion,
            ink=True,
        )

    def titulo(t):
        return ft.Text(t, size=13, color="#94A3B8", weight="bold")

    def campo(titulo_txt, valor="", tipo_teclado=ft.KeyboardType.TEXT):
        tf = ft.TextField(
            hint_text=titulo_txt,
            value=str(valor or ""),
            bgcolor="white",
            color="black",
            border_radius=10,
            content_padding=12,
            keyboard_type=tipo_teclado,
        )
        return ft.Column([titulo(titulo_txt), tf], spacing=4, tight=True)

    def card(contenido, color="#1E293B"):
        return ft.Container(
            content=ft.Column(contenido, spacing=10),
            bgcolor=color,
            border_radius=16,
            padding=16,
        )

    def box(contenido):
        return ft.Container(
            content=ft.Column(contenido, spacing=4),
            bgcolor="#0F172A",
            border_radius=10,
            padding=10,
        )

    f_cliente = campo("Cliente / Trabajo", tipo_teclado=ft.KeyboardType.TEXT)
    f_fCot = campo("Fecha cotización", tipo_teclado=ft.KeyboardType.NUMBER)
    f_cot = campo("Cotización total $", tipo_teclado=ft.KeyboardType.NUMBER)
    f_pct = campo("MI % DE GANANCIA", tipo_teclado=ft.KeyboardType.NUMBER)
    f_fAnt = campo("Fecha anticipo", tipo_teclado=ft.KeyboardType.NUMBER)
    f_ant = campo("Anticipo $", tipo_teclado=ft.KeyboardType.NUMBER)
    f_abFecha = campo("Fecha abono", tipo_teclado=ft.KeyboardType.NUMBER)
    f_abDesc = campo("Descripción abono", tipo_teclado=ft.KeyboardType.TEXT)
    f_abMonto = campo("Monto $", tipo_teclado=ft.KeyboardType.NUMBER)
    f_gFecha = campo("Fecha gasto", tipo_teclado=ft.KeyboardType.NUMBER)
    f_gDesc = campo("Ej: Pintura", tipo_teclado=ft.KeyboardType.TEXT)
    f_gMonto = campo("Monto estimado $", tipo_teclado=ft.KeyboardType.NUMBER)
    rep_desde = campo("De fecha", tipo_teclado=ft.KeyboardType.NUMBER)
    rep_hasta = campo("A fecha", tipo_teclado=ft.KeyboardType.NUMBER)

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
        f_cliente.controls[1].value = c.get("cliente", "")
        f_cot.controls[1].value = fmt_input(c.get("cot", 0)) if c.get("cot", 0) else ""
        f_pct.controls[1].value = fmt_input(c.get("pct", 30))
        f_fCot.controls[1].value = c.get("fCot", "")
        f_fAnt.controls[1].value = c.get("fAnt", "")
        f_ant.controls[1].value = fmt_input(c.get("ant", 0)) if c.get("ant", 0) else ""
        calc()
        page.update()

    def calc(e=None):
        guardar_campos()
        c = cur()
        cot = c["cot"]
        p = c["pct"] / 100
        ant = c["ant"]
        est = sum(g["m"] for g in c["gastos"])
        comp = sum(g["m"] for g in c["gastos"] if g["comprado"])
        falta = est - comp
        ta = ant + sum(a["m"] for a in c["abonos"])
        ganT = cot * p
        pres = cot - ganT
        ganAp = ta * p
        para = ta - ganAp
        ganR = cot - comp
        porc = round(ganR / cot * 100, 2) if cot else 0
        enM = para - comp

        gan_total.value = fmt(ganT)
        pres_gastar.value = fmt(pres)
        estado_txt.value = f"TERMINADA el {c['fechaFin']}" if c["terminada"] else "EN CURSO"
        tot_ab.value = fmt(ta)
        deben.value = fmt(cot - ta)
        gan_apart.value = fmt(ganAp)
        para_gastar.value = fmt(para)
        tot_est.value = fmt(est)
        tot_comp.value = fmt(comp)
        tot_falta.value = fmt(falta)
        en_mano.value = fmt(enM)
        gan_real.value = fmt(ganR)
        porc_real.value = f"{porc}% de ganancia real"
        resumen.value = f"Cotizado {fmt(cot)} - Ya comprado {fmt(comp)} = Si terminas hoy ganas {fmt(ganR)}"
        detalle_caja.value = (
            f"Para gastar tienes {fmt(para)} - Ya compraste {fmt(comp)} = Te queda {fmt(enM)}. "
            f"Te falta por comprar {fmt(falta)}. Tu ganancia apartada {fmt(ganAp)} NO se toca."
        )

        sin_dinero_compras = enM <= 0

        if enM < 0:
            en_mano.color = "#EF4444"
            alerta.bgcolor = "#450A0A"
            alerta_txt.value = "YA TE ACABASTE LO PARA GASTAR - PIDE ABONO YA"
        elif para > 0 and enM <= para * 0.2:
            en_mano.color = "#EAB308"
            alerta.bgcolor = "#422006"
            alerta_txt.value = "TE QUEDA POCO PARA GASTAR - YA PIDE ABONO"
        else:
            en_mano.color = "#22C55E"
            alerta.bgcolor = "#14532D"
            alerta_txt.value = "TIENES LANA PARA SEGUIR JALANDO"

        desde = rep_desde.controls[1].value
        hasta = rep_hasta.controls[1].value
        anio = date.today().year
        totP = 0
        cntP = 0
        totA = 0
        cntA = 0

        for ch in chambas:
            if not ch.get("terminada"):
                continue
            f = ch.get("fechaFin") or ch.get("fCot")
            if not f:
                continue
            g = (ch.get("cot") or 0) - sum(x["m"] for x in ch.get("gastos", []) if x.get("comprado"))
            if f.startswith(str(anio)):
                totA += g
                cntA += 1
            if desde and hasta and desde <= f <= hasta:
                totP += g
                cntP += 1

        gan_periodo.value = fmt(totP) if desde and hasta else "Elige fechas arriba"
        det_periodo.value = f"{cntP} chambas terminadas del {desde} al {hasta}" if desde and hasta else ""
        gan_anio.value = fmt(totA)
        det_anio.value = f"{cntA} chambas terminadas en {anio}"

        lista_chambas.controls.clear()
        for i, ch in enumerate(chambas):
            cc = sum(g["m"] for g in ch.get("gastos", []) if g.get("comprado"))
            ta2 = ch.get("ant", 0) + sum(a["m"] for a in ch.get("abonos", []))
            par = ta2 - ta2 * (ch.get("pct", 30) / 100)
            queda = par - cc
            col = "#22C55E" if i == idx[0] else "#334155"

            def cambiar(e, ii=i):
                guardar_campos()
                idx[0] = ii
                cargar()

            lista_chambas.controls.append(
                ft.Container(
                    content=ft.Text(
                        f"{ch.get('cliente') or ch.get('nombre')} - {fmt(queda)} para gastar",
                        color="white",
                    ),
                    bgcolor=col,
                    border_radius=10,
                    padding=10,
                    on_click=cambiar,
                    ink=True,
                )
            )

        lista_gastos.controls.clear()
        for i, g in enumerate(c["gastos"]):
            def tog(e, ii=i):
                gg = c["gastos"][ii]
                gg["comprado"] = not gg["comprado"]
                calc()

            def borrar_g(e, ii=i):
                c["gastos"].pop(ii)
                calc()

            def editar_g(e, ii=i):
                gg = c["gastos"].pop(ii)
                f_gFecha.controls[1].value = gg["f"]
                f_gDesc.controls[1].value = gg["d"]
                f_gMonto.controls[1].value = fmt_input(gg["m"])
                aviso_editar_gasto.value = f"EDITANDO: {gg['d']} - Corrige el monto arriba y vuelve a darle + Agregar"
                calc()

            if sin_dinero_compras:
                texto_compra = "Sin saldo"
                color_compra = "#EF4444"
            elif g["comprado"]:
                texto_compra = "Comprado"
                color_compra = "#38BDF8"
            else:
                texto_compra = "Comprar"
                color_compra = "#22C55E"

            lista_gastos.controls.append(
                ft.Container(
                    content=ft.Column([
                        ft.Row([
                            ft.Text(
                                f"{g['f']} - {g['d']} {'COMPRADO' if g['comprado'] else 'ESTIMADO'}",
                                color="white",
                                expand=True,
                            ),
                            ft.Text(fmt(g["m"]), weight="bold", color="white"),
                        ]),
                        ft.Row([
                            mini(texto_compra, tog, color_compra),
                            mini("Editar", editar_g, "#F59E0B"),
                            mini("X", borrar_g, "#EF4444"),
                        ], spacing=6),
                    ]),
                    bgcolor="#0F172A",
                    border_radius=10,
                    padding=8,
                )
            )

        lista_abonos.controls.clear()
        for i, a in enumerate(c["abonos"]):
            def bor_a(e, ii=i):
                c["abonos"].pop(ii)
                calc()

            def editar_ab(e, ii=i):
                aa = c["abonos"].pop(ii)
                f_abFecha.controls[1].value = aa["f"]
                f_abDesc.controls[1].value = aa["d"]
                f_abMonto.controls[1].value = fmt_input(aa["m"])
                aviso_editar_abono.value = f"EDITANDO: {aa['d']} - Corrige arriba y

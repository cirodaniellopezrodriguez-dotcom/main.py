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


def cobro_extra_cliente(gasto_extra, pct_ganancia):
    g_val = max(0.0, num(gasto_extra, 0))
    p_val = max(0.0, min(95.0, num(pct_ganancia, 30)))
    factor = 1.0 - (p_val / 100.0)
    if factor <= 0:
        return g_val, 0.0
    cobro = g_val / factor
    gan = cobro - g_val
    return cobro, gan


def monto_comprado_gasto(g):
    total = num(g.get("m", 0), 0)
    if "gastado" in g and g["gastado"] is not None:
        val = num(g.get("gastado", 0), 0)
        return max(0.0, min(val, total)) if total > 0 else max(0.0, val)
    return total if g.get("comprado") else 0.0


def normalizar_gasto(g):
    total = num(g.get("m", 0), 0)
    if "gastado" in g and g["gastado"] is not None:
        gastado = num(g.get("gastado", 0), 0)
    else:
        gastado = total if g.get("comprado") else 0.0
    comprado = bool(g.get("comprado")) or (total > 0 and gastado >= total - 1e-9)
    return {
        "d": g.get("d", ""),
        "m": total,
        "gastado": gastado,
        "f": g.get("f", hoy()),
        "comprado": comprado,
    }


def chambas_iniciales():
    return [
        {
            "nombre": "Chamba 1",
            "cliente": "Arq Alejandro/SGS/ espiroducto",
            "cot": 65632.8,
            "pct": 30,
            "fCot": "10/11/2026",
            "fAnt": "02/12/2026",
            "ant": 46600,
            "gastos": [
                {"d": "Fabricacion de espiroducto", "m": 12675.47, "gastado": 12675.47, "f": "2026-12-11", "comprado": True},
                {"d": "Transporte tinypack", "m": 2093.38, "gastado": 2093.38, "f": "2026-12-11", "comprado": True},
                {"d": "Gasolina", "m": 500, "gastado": 500, "f": "2026-12-11", "comprado": True},
                {"d": "Andamios", "m": 800, "gastado": 476, "f": "2026-12-11", "comprado": False},
                {"d": "Pijas", "m": 300, "gastado": 180, "f": "2026-12-11", "comprado": False},
                {"d": "Discos de corte", "m": 50, "gastado": 0, "f": "2026-12-11", "comprado": False},
                {"d": "Seguro social", "m": 2500, "gastado": 0, "f": "2026-12-11", "comprado": False},
                {"d": "Ayudante", "m": 2500, "gastado": 0, "f": "2026-12-11", "comprado": False},
                {"d": "equipo de seguridad", "m": 3000, "gastado": 0, "f": "2026-12-14", "comprado": False},
                {"d": "soporteria", "m": 2000, "gastado": 1300, "f": "2026-12-17", "comprado": False},
            ],
            "extras": [
                {
                    "d": "angulo y solera",
                    "detalle": "soporte de campana",
                    "m": 800,
                    "pct": 30,
                    "f": "2026-12-17",
                }
            ],
            "abonos": [
                {"d": "compra de material", "m": 5000, "f": "2026-12-16"},
            ],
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
                {"d": "Lamina galvanizada", "m": 7000, "gastado": 7000, "f": "2026-12-11", "comprado": True},
                {"d": "Difusores", "m": 12600, "gastado": 12600, "f": "2026-12-11", "comprado": True},
                {"d": "Flexibles", "m": 2500, "gastado": 2500, "f": "2026-12-11", "comprado": True},
                {"d": "Sinchos", "m": 200, "gastado": 200, "f": "2026-12-11", "comprado": True},
                {"d": "Gasolina", "m": 500, "gastado": 500, "f": "2026-12-11", "comprado": True},
                {"d": "Fibra de vidrio", "m": 1450, "gastado": 1450, "f": "2026-12-13", "comprado": True},
            ],
            "extras": [],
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
        "extras": [],
        "abonos": [],
        "terminada": False,
        "fechaFin": "",
    }


def rutas_posibles():
    rutas = []
    for k in ("FLET_APP_STORAGE_DATA", "HOME", "TMPDIR", "TEMP"):
        base = os.environ.get(k)
        if base:
            rutas.append(os.path.join(base, "trabajos_respaldo.json"))
    rutas.append("trabajos_respaldo.json")
    return rutas


def main(page: ft.Page):
    page.title = "Contabilidad Trabajos"
    page.bgcolor = "#0F172A"
    page.scroll = "auto"
    page.padding = 16

    estado_guardado = ft.Text(
        "Verificando guardado...",
        size=11,
        color="#94A3B8",
    )

    def normalizar_chambas(lista):
        out = []
        for i, ch in enumerate(lista):
            gastos_limpios = [normalizar_gasto(x) for x in ch.get("gastos", [])]
            extras_limpios = [
                {
                    "d": x.get("d", ""),
                    "detalle": x.get("detalle", ""),
                    "m": num(x.get("m", 0), 0),
                    "pct": num(x.get("pct", ch.get("pct", 30)), ch.get("pct", 30)),
                    "f": x.get("f", hoy()),
                }
                for x in ch.get("extras", [])
            ]
            item = dict(ch)
            item.setdefault("nombre", f"Chamba {i + 1}")
            item.setdefault("cliente", "")
            item.setdefault("cot", 0)
            item.setdefault("pct", 30)
            item.setdefault("fCot", "")
            item.setdefault("fAnt", "")
            item.setdefault("ant", 0)
            item.setdefault("abonos", [])
            item.setdefault("terminada", False)
            item.setdefault("fechaFin", "")
            item["gastos"] = gastos_limpios
            item["extras"] = extras_limpios
            out.append(item)
        return out

    def cargar_datos():
        for ruta in rutas_posibles():
            try:
                if ruta and os.path.exists(ruta):
                    with open(ruta, "r", encoding="utf-8") as f:
                        data = json.load(f)
                        if isinstance(data, list) and len(data) > 0:
                            return normalizar_chambas(data)
            except Exception:
                pass
        try:
            v = page.client_storage.get("trabajosV1")
            if v:
                data = json.loads(v) if isinstance(v, str) else v
                if isinstance(data, list) and len(data) > 0:
                    return normalizar_chambas(data)
        except Exception:
            pass
        return []

    def guardar_datos():
        payload = json.dumps(chambas, ensure_ascii=False, indent=2)
        ok = False
        for ruta in rutas_posibles():
            try:
                with open(ruta, "w", encoding="utf-8") as f:
                    f.write(payload)
                ok = True
                break
            except Exception:
                pass
        try:
            page.client_storage.set("trabajosV1", payload)
            ok = True
        except Exception:
            pass
        if ok:
            estado_guardado.value = f"Guardado automatico activo ({hoy()})"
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

    def mini(texto, accion, color="#334155", color_texto="white"):
        return ft.Container(
            content=ft.Text(texto, color=color_texto, weight="bold", size=13),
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
    f_fCot = campo("Fecha cotizacion", tipo_teclado=ft.KeyboardType.NUMBER)
    f_cot = campo("Cotizacion total $", tipo_teclado=ft.KeyboardType.NUMBER)
    f_pct = campo("MI % DE GANANCIA", tipo_teclado=ft.KeyboardType.NUMBER)
    f_fAnt = campo("Fecha anticipo", tipo_teclado=ft.KeyboardType.NUMBER)
    f_ant = campo("Anticipo $", tipo_teclado=ft.KeyboardType.NUMBER)
    f_abFecha = campo("Fecha abono", tipo_teclado=ft.KeyboardType.NUMBER)
    f_abDesc = campo("Descripcion abono", tipo_teclado=ft.KeyboardType.TEXT)
    f_abMonto = campo("Monto $", tipo_teclado=ft.KeyboardType.NUMBER)
    f_gFecha = campo("Fecha gasto", tipo_teclado=ft.KeyboardType.NUMBER)
    f_gDesc = campo("Ej: Pintura", tipo_teclado=ft.KeyboardType.TEXT)
    f_gMonto = campo("Monto estimado total $", tipo_teclado=ft.KeyboardType.NUMBER)
    f_exFecha = campo("Fecha extra", tipo_teclado=ft.KeyboardType.NUMBER)
    f_exDesc = campo("Concepto extra (Ej: Fabricacion e instalacion extra)", tipo_teclado=ft.KeyboardType.TEXT)
    f_exDetalle = campo("Detalle del concepto", tipo_teclado=ft.KeyboardType.TEXT)
    f_exMonto = campo("Tu gasto en este extra $", tipo_teclado=ft.KeyboardType.NUMBER)
    f_exPct = campo("% ganancia extra (Ej: 30, 40, 50, 60)", valor="30", tipo_teclado=ft.KeyboardType.NUMBER)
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
    tot_extras_gasto = ft.Text("$0", color="#CBD5E1", weight="bold")
    tot_extras_cobro = ft.Text("$0", color="#FBBF24", weight="bold")
    en_mano = ft.Text("$0", size=32, weight="bold", color="#22C55E")
    alerta_txt = ft.Text("", weight="bold", color="white", text_align="center")
    alerta = ft.Container(content=alerta_txt, bgcolor="#14532D", border_radius=10, padding=10)
    detalle_caja = ft.Text("", size=12, color="#94A3B8", text_align="center")
    gan_real = ft.Text("$0", size=32, color="#22C55E", weight="bold")
    porc_real = ft.Text("0% de ganancia real", size=18, weight="bold", color="white")
    resumen = ft.Text("", size=12, color="#94A3B8", text_align="center")
    lista_gastos = ft.Column(spacing=8)
    lista_extras = ft.Column(spacing=6)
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
        f_exPct.controls[1].value = fmt_input(c.get("pct", 30))
        calc()
        page.update()

    def calc(e=None):
        guardar_campos()
        c = cur()
        cot = c["cot"]
        p = c["pct"] / 100
        ant = c["ant"]
        est = sum(num(g.get("m", 0), 0) for g in c["gastos"])
        comp = sum(monto_comprado_gasto(g) for g in c["gastos"])

        extras_gasto_tot = 0.0
        extras_cobro_tot = 0.0
        for x in c.get("extras", []):
            g_x = num(x.get("m", 0), 0)
            pct_x = num(x.get("pct", c["pct"]), c["pct"])
            cob_x, _ = cobro_extra_cliente(g_x, pct_x)
            extras_gasto_tot += g_x
            extras_cobro_tot += cob_x

        falta = est - comp
        ta = ant + sum(a["m"] for a in c["abonos"])
        ganT = cot * p
        pres = cot - ganT
        ganAp = ta * p
        para = ta - ganAp
        ganR = (cot + extras_cobro_tot) - comp
        porc = round(ganR / (cot + extras_cobro_tot) * 100, 2) if (cot + extras_cobro_tot) else 0
        enM = para - comp

        gan_total.value = fmt(ganT)
        pres_gastar.value = fmt(pres)
        estado_txt.value = f"TERMINADA el {c['fechaFin']}" if c["terminada"] else "EN CURSO"
        tot_ab.value = fmt(ta)
        deben.value = fmt((cot + extras_cobro_tot) - ta)
        gan_apart.value = fmt(ganAp)
        para_gastar.value = fmt(para)
        tot_est.value = fmt(est)
        tot_comp.value = fmt(comp)
        tot_falta.value = fmt(falta)
        tot_extras_gasto.value = fmt(extras_gasto_tot)
        tot_extras_cobro.value = fmt(extras_cobro_tot)
        en_mano.value = fmt(enM)
        gan_real.value = fmt(ganR)
        porc_real.value = f"{porc}% de ganancia real"
        resumen.value = (
            f"Cotizado {fmt(cot)} + Cobro extras {fmt(extras_cobro_tot)} - Ya comprado {fmt(comp)} = Si terminas hoy ganas {fmt(ganR)}"
        )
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
            g_comp = sum(monto_comprado_gasto(x) for x in ch.get("gastos", []))
            ex_cob = sum(
                cobro_extra_cliente(x.get("m", 0), x.get("pct", ch.get("pct", 30)))[0]
                for x in ch.get("extras", [])
            )
            g = ((ch.get("cot") or 0) + ex_cob) - g_comp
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
            cc = sum(monto_comprado_gasto(g) for g in ch.get("gastos", []))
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
            total_g = num(g.get("m", 0), 0)
            gastado_g = monto_comprado_gasto(g)
            restante_g = max(0.0, total_g - gastado_g)
            completo_g = total_g > 0 and gastado_g >= total_g - 1e-9
            parcial_g = (not completo_g) and (not g.get("comprado")) and (gastado_g > 0)

            tf_parcial = ft.TextField(
                hint_text="Monto a gastar ahorita $",
                value=fmt_input(restante_g) if restante_g > 0 else "",
                bgcolor="white",
                color="black",
                border_radius=8,
                content_padding=8,
                keyboard_type=ft.KeyboardType.NUMBER,
                expand=True,
            )

            def aplicar_parcial(e, ii=i, campo_p=tf_parcial):
                gg = c["gastos"][ii]
                tot_item = num(gg.get("m", 0), 0)
                actual_g = monto_comprado_gasto(gg)
                abono_parcial = num(campo_p.value, 0)
                if abono_parcial <= 0:
                    return
                nuevo_gastado = min(tot_item, actual_g + abono_parcial) if tot_item > 0 else actual_g + abono_parcial
                gg["gastado"] = nuevo_gastado
                gg["comprado"] = bool(tot_item > 0 and nuevo_gastado >= tot_item - 1e-9)
                calc()

            def tog(e, ii=i):
                gg = c["gastos"][ii]
                tot_item = num(gg.get("m", 0), 0)
                actual_g = monto_comprado_gasto(gg)
                esta_comprado = bool(gg.get("comprado")) or (tot_item > 0 and actual_g >= tot_item - 1e-9)
                if esta_comprado:
                    gg["comprado"] = False
                    gg["gastado"] = 0.0
                else:
                    gg["comprado"] = True
                    gg["gastado"] = tot_item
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

            color_texto_compra = "white"
            if sin_dinero_compras:
                texto_compra = "Sin saldo"
                color_compra = "#EF4444"
            elif completo_g or g.get("comprado"):
                texto_compra = "Comprado"
                color_compra = "#38BDF8"
            elif parcial_g:
                texto_compra = "En uso"
                color_compra = "#EAB308"
                color_texto_compra = "black"
            else:
                texto_compra = "Comprar"
                color_compra = "#22C55E"

            if completo_g or g.get("comprado"):
                etiqueta_estado = "COMPRADO"
            elif parcial_g:
                etiqueta_estado = f"PARCIAL ({fmt(gastado_g)}/{fmt(total_g)})"
            else:
                etiqueta_estado = "ESTIMADO"

            lista_gastos.controls.append(
                ft.Container(
                    content=ft.Column([
                        ft.Row([
                            ft.Text(
                                f"{g['f']} - {g['d']} [{etiqueta_estado}]",
                                color="white",
                                expand=True,
                            ),
                            ft.Text(fmt(total_g), weight="bold", color="white"),
                        ]),
                        ft.Text(
                            f"Gastado: {fmt(gastado_g)}  |  Falta de este material: {fmt(restante_g)}",
                            size=12,
                            color="#94A3B8",
                        ),
                        ft.Row([
                            tf_parcial,
                            mini("Abonar gasto", aplicar_parcial, "#0284C7"),
                        ], spacing=6),
                        ft.Row([
                            mini(texto_compra, tog, color_compra, color_texto_compra),
                            mini("Editar", editar_g, "#F59E0B"),
                            mini("X", borrar_g, "#EF4444"),
                        ], spacing=6),
                    ], spacing=6),
                    bgcolor="#0F172A",
                    border_radius=10,
                    padding=10,
                )
            )

        lista_extras.controls.clear()
        for i, ex in enumerate(c.get("extras", [])):
            g_ex = num(ex.get("m", 0), 0)
            pct_ex = num(ex.get("pct", c["pct"]), c["pct"])
            cob_ex, gan_ex = cobro_extra_cliente(g_ex, pct_ex)
            det_ex = ex.get("detalle", "")

            def bor_ex(e, ii=i):
                c["extras"].pop(ii)
                calc()

            lineas_ex = [
                ft.Column([
                    ft.Text(f"{ex['f']} - {ex['d']}", color="white"),
                    ft.Text(f"Cobrar: {fmt(cob_ex)}", weight="bold", color="#FBBF24", size=15),
                ], spacing=2),
            ]
            if det_ex:
                lineas_ex.append(
                    ft.Text(f"Detalle: {det_ex}", size=12, color="#CBD5E1")
                )
            lineas_ex.append(
                ft.Text(
                    f"Tu gasto: {fmt(g_ex)}  |  Ganancia ({fmt_input(pct_ex)}%): {fmt(gan_ex)}",
                    size=12,
                    color="#94A3B8",
                )
            )
            lineas_ex.append(
                ft.Row([
                    mini("X", bor_ex, "#EF4444"),
                ], spacing=6)
            )

            lista_extras.controls.append(
                ft.Container(
                    content=ft.Column(lineas_ex, spacing=4),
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
                aviso_editar_abono.value = f"EDITANDO: {aa['d']} - Corrige arriba y vuelve a darle + Agregar abono"
                calc()

            lista_abonos.controls.append(
                ft.Container(
                    content=ft.Column([
                        ft.Row([
                            ft.Text(f"{a['f']} - {a['d']}", color="white", expand=True),
                            ft.Text(fmt(a["m"]), weight="bold", color="white"),
                        ]),
                        ft.Row([
                            mini("Editar", editar_ab, "#F59E0B"),
                            mini("X", bor_a, "#EF4444"),
                        ], spacing=6),
                    ]),
                    bgcolor="#0F172A",
                    border_radius=10,
                    padding=8,
                )
            )

        guardar_datos()
        page.update()

    def add_abono(e):
        m = num(f_abMonto.controls[1].value, 0)
        if not m:
            return
        cur()["abonos"].append({
            "d": f_abDesc.controls[1].value or "Abono",
            "m": m,
            "f": f_abFecha.controls[1].value or hoy(),
        })
        f_abDesc.controls[1].value = ""
        f_abMonto.controls[1].value = ""
        aviso_editar_abono.value = ""
        calc()

    def add_gasto(e):
        m = num(f_gMonto.controls[1].value, 0)
        if not m or not f_gDesc.controls[1].value:
            return
        cur()["gastos"].append({
            "d": f_gDesc.controls[1].value,
            "m": m,
            "gastado": 0.0,
            "f": f_gFecha.controls[1].value or hoy(),
            "comprado": False,
        })
        f_gDesc.controls[1].value = ""
        f_gMonto.controls[1].value = ""
        aviso_editar_gasto.value = ""
        calc()

    def add_extra(e):
        m = num(f_exMonto.controls[1].value, 0)
        if not m or not f_exDesc.controls[1].value:
            return
        pct_val = num(f_exPct.controls[1].value, cur().get("pct", 30))
        cur().setdefault("extras", []).append({
            "d": f_exDesc.controls[1].value,
            "detalle": f_exDetalle.controls[1].value or "",
            "m": m,
            "pct": pct_val,
            "f": f_exFecha.controls[1].value or hoy(),
        })
        f_exDesc.controls[1].value = ""
        f_exDetalle.controls[1].value = ""
        f_exMonto.controls[1].value = ""
        calc()

    def nueva_chamba(e):
        guardar_campos()
        chambas.append(chamba_vacia(len(chambas) + 1))
        idx[0] = len(chambas) - 1
        cargar()

    def terminar(e):
        c = cur()
        c["terminada"] = not c["terminada"]
        c["fechaFin"] = hoy() if c["terminada"] else ""
        calc()

    def borrar(e):
        chambas.pop(idx[0])
        if not chambas:
            chambas.append(chamba_vacia(1))
        idx[0] = 0
        cargar()

    for tf in [f_cliente, f_fCot, f_cot, f_pct, f_fAnt, f_ant, rep_desde, rep_hasta]:
        tf.controls[1].on_change = calc

    page.add(
        ft.Text("CONTABILIDAD TRABAJOS", size=20, weight="bold", color="white"),
        estado_guardado,
        card([
            ft.Text("MIS GANANCIAS GENERALES", weight="bold", color="white"),
            rep_desde,
            rep_hasta,
            box([ft.Text("GANASTE EN ESE PERIODO", size=12, color="#94A3B8"), gan_periodo, det_periodo]),
            box([ft.Text(f"EN ESTE ANO {date.today().year} HAS GANADO", size=12, color="#94A3B8"), gan_anio, det_anio]),
        ], "#312E81"),
        card([
            ft.Text("ELIGE CHAMBA:", weight="bold", color="white"),
            lista_chambas,
            btn("+ AGREGAR OTRA CHAMBA", "#A855F7", nueva_chamba),
        ]),
        card([
            f_cliente,
            f_fCot,
            f_cot,
            f_pct,
            box([
                ft.Row([ft.Text("Mi ganancia si termino: ", color="white"), gan_total]),
                ft.Row([ft.Text("Presupuesto para gastar: ", color="white"), pres_gastar]),
                ft.Row([ft.Text("Estado: ", color="white"), estado_txt]),
                btn("Cambiar a Terminada / En curso", "#22C55E", terminar),
            ]),
            f_fAnt,
            f_ant,
            ft.Row([ft.Text("Total cobrado: ", color="#94A3B8"), tot_ab, ft.Text("  Te deben: ", color="#94A3B8"), deben]),
            box([
                ft.Row([ft.Text("Tu ganancia apartada: ", color="white"), gan_apart]),
                ft.Row([ft.Text("Para gastar: ", color="white"), para_gastar]),
            ]),
        ]),
        card([
            ft.Text("ABONOS", weight="bold", color="white"),
            aviso_editar_abono,
            f_abFecha,
            f_abDesc,
            f_abMonto,
            btn("+ Agregar abono", "#F59E0B", add_abono),
            lista_abonos,
        ]),
        card([
            ft.Text("LISTA DE MATERIAL / GASTOS", weight="bold", color="white"),
            ft.Text(
                "ESTIMADO = para cotizar, no te lo descuenta. ABONAR GASTO = anota cuanto vas gastando ahorita de ese material; al completar el total pasa a COMPRADO.",
                size=12,
                color="#94A3B8",
            ),
            aviso_editar_gasto,
            f_gFecha,
            f_gDesc,
            f_gMonto,
            btn("+ Agregar a la lista (Estimado)", "#38BDF8", add_gasto),
            box([ft.Row([ft.Text("Total estimado: ", color="white"), tot_est, ft.Text("  Ya comprado: ", color="white"), tot_comp, ft.Text("  Falta: ", color="white"), tot_falta])]),
            lista_gastos,
        ]),
        card([
            ft.Text("EXTRAS / IMPREVISTOS (COBRABLES)", weight="bold", color="white"),
            ft.Text(
                "Anota el concepto, el detalle, lo que gastaste y el % de ganancia que quieres cargarle para saber cuanto cobrarle al cliente.",
                size=12,
                color="#94A3B8",
            ),
            f_exFecha,
            f_exDesc,
            f_exDetalle,
            f_exMonto,
            f_exPct,
            btn("+ Agregar gasto extra", "#F59E0B", add_extra),
            box([
                ft.Row([ft.Text("Gasto en extras: ", color="white"), tot_extras_gasto]),
                ft.Row([ft.Text("Cobro extras: ", color="white"), tot_extras_cobro]),
            ]),
            lista_extras,
        ]),
        card([
            ft.Text("DINERO PARA GASTAR QUE TE QUEDA", size=12, color="#94A3B8", text_align="center"),
            en_mano,
            alerta,
            detalle_caja,
            ft.Divider(),
            ft.Text("GANANCIA REAL SI TERMINAS HOY (Cotizacion + Cobro extras - Lo comprado)", size=12, color="#94A3B8", text_align="center"),
            gan_real,
            porc_real,
            resumen,
        ]),
        btn("BORRAR ESTA CHAMBA", "#EF4444", borrar),
    )

    f_abFecha.controls[1].value = hoy()
    f_gFecha.controls[1].value = hoy()
    f_exFecha.controls[1].value = hoy()
    rep_desde.controls[1].value = f"{date.today().year}-01-01"
    rep_hasta.controls[1].value = hoy()
    cargar()


if __name__ == "__main__":
    if hasattr(ft, "run"):
        ft.run(main)
    elif hasattr(ft, "app"):
        ft.app(main)
    else:
        ft.main(main)

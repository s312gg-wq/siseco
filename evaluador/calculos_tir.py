import math


def calcular_van(flujos, tasa):
    """Calcula el Valor Actual Neto (VAN) para una lista de flujos y una tasa decimal."""
    return sum(flujo / ((1.0 + tasa) ** periodo) for periodo, flujo in enumerate(flujos))


def clasificar_flujo(flujos):
    """Clasifica el flujo en Simple o Complejo/Mixto según sus cambios de signo."""
    signos = [1 if f > 0 else -1 for f in flujos if f != 0]
    cambios = sum(1 for i in range(1, len(signos)) if signos[i] != signos[i - 1])
    tipo = "Simple" if cambios <= 1 else "Complejo / Mixto"
    return {"tipo": tipo, "cambios_signo": cambios}


def calcular_tir(flujos, tasa_min=-0.90, tasa_max=2.0, pasos=5000):
    """Encuentra las tasas i* (en porcentaje) donde VAN(i*) = 0."""
    raices = []
    delta = (tasa_max - tasa_min) / pasos
    t_prev = tasa_min
    v_prev = calcular_van(flujos, t_prev)

    for k in range(1, pasos + 1):
        t_curr = tasa_min + k * delta
        v_curr = calcular_van(flujos, t_curr)

        if math.isclose(v_curr, 0.0, abs_tol=1e-7):
            raices.append(t_curr)
        elif v_prev * v_curr < 0:
            izq, der = t_prev, t_curr
            f_izq = v_prev
            for _ in range(60):
                med = (izq + der) / 2.0
                f_med = calcular_van(flujos, med)
                if math.isclose(f_med, 0.0, abs_tol=1e-9) or (der - izq) < 1e-9:
                    izq = der = med
                    break
                if f_izq * f_med <= 0:
                    der = med
                else:
                    izq = med
                    f_izq = f_med
            raices.append((izq + der) / 2.0)

        t_prev, v_prev = t_curr, v_curr

    unicas = []
    for r in sorted(raices):
        if not unicas or abs(r - unicas[-1]) > 1e-4:
            unicas.append(round(r * 100.0, 2))
    return unicas


def construir_flujos_parametros(inversion, ingreso_base, gradiente, salvamento, n_anios):
    """Construye la lista de flujos [F0, F1, ..., Fn] a partir de P, A, G, VS y n."""
    flujos = [-abs(float(inversion))]
    for anio in range(1, int(n_anios) + 1):
        flujo = float(ingreso_base) + (anio - 1) * float(gradiente)
        if anio == int(n_anios):
            flujo += float(salvamento)
        flujos.append(round(flujo, 2))
    return flujos


def evaluar_tir(flujos, tmar_pct):
    """Evalúa los flujos frente a la TMAR y devuelve todo listo para mostrar en pantalla."""
    tmar = float(tmar_pct) / 100.0
    clasificacion = clasificar_flujo(flujos)
    raices_pct = calcular_tir(flujos)
    van_tmar = round(calcular_van(flujos, tmar), 2)
    tir_principal = raices_pct[0] if raices_pct else None

    if clasificacion["tipo"] == "Simple" and tir_principal is not None:
        if tir_principal >= float(tmar_pct):
            conviene = True
            decision = f"Sí conviene invertir (TIR {tir_principal:.2f}% >= TMAR {float(tmar_pct):.2f}%)."
        else:
            conviene = False
            decision = f"No conviene invertir (TIR {tir_principal:.2f}% < TMAR {float(tmar_pct):.2f}%)."
    else:
        conviene = van_tmar >= 0
        tasas_txt = ", ".join(f"{r:.2f}%" for r in raices_pct) if raices_pct else "ninguna en el rango"
        decision = f"Flujo {clasificacion['tipo']} (tasas encontradas: {tasas_txt}). VAN a TMAR = ${van_tmar}."

    tabla_flujos = [{"periodo": i, "flujo": f} for i, f in enumerate(flujos)]

    return {
        "tabla_flujos": tabla_flujos,
        "clasificacion": clasificacion,
        "raices_pct": raices_pct,
        "tir_principal": tir_principal,
        "van_tmar": van_tmar,
        "tmar_pct": float(tmar_pct),
        "conviene": conviene,
        "decision": decision,
    }
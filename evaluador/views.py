from django.shortcuts import render
from .calculos_tir import construir_flujos_parametros, evaluar_tir


def calcular_tir_view(request):
    resultado = None
    error = None
    valores_previos = {
        "modo": "parametros",
        "inversion": "35000",
        "ingreso_base": "7800",
        "gradiente": "600",
        "salvamento": "6000",
        "n_anios": "5",
        "tmar": "8",
        "flujos_texto": "-35000, 7800, 8400, 9000, 9600, 16200",
    }

    if request.method == "POST":
        modo = request.POST.get("modo", "parametros")
        valores_previos["modo"] = modo

        try:
            tmar = float(request.POST.get("tmar", "0"))
            valores_previos["tmar"] = request.POST.get("tmar", "")

            if modo == "parametros":
                inversion = float(request.POST.get("inversion", "0"))
                ingreso_base = float(request.POST.get("ingreso_base", "0"))
                gradiente = float(request.POST.get("gradiente", "0"))
                salvamento = float(request.POST.get("salvamento", "0"))
                n_anios = int(request.POST.get("n_anios", "0"))

                valores_previos.update({
                    "inversion": request.POST.get("inversion", ""),
                    "ingreso_base": request.POST.get("ingreso_base", ""),
                    "gradiente": request.POST.get("gradiente", ""),
                    "salvamento": request.POST.get("salvamento", ""),
                    "n_anios": request.POST.get("n_anios", ""),
                })

                if n_anios <= 0:
                    raise ValueError("El número de años debe ser mayor que 0.")

                flujos = construir_flujos_parametros(
                    inversion, ingreso_base, gradiente, salvamento, n_anios
                )
            else:
                flujos_texto = request.POST.get("flujos_texto", "")
                valores_previos["flujos_texto"] = flujos_texto
                partes = [p.strip() for p in flujos_texto.split(",") if p.strip()]
                if len(partes) < 2:
                    raise ValueError("Ingresa al menos dos flujos separados por coma (ej. -1000, 400, 800).")
                flujos = [float(p) for p in partes]

            resultado = evaluar_tir(flujos, tmar)
        except ValueError as e:
            error = str(e)

    return render(
        request,
        "evaluador/calcular_tir.html",
        {"resultado": resultado, "error": error, "valores": valores_previos},
    )
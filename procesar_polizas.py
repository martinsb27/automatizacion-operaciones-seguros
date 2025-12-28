import pandas as pd

def procesar_polizas(ruta_archivo):
    # Leer archivo
    df = pd.read_excel(ruta_archivo)

    # Eliminar primas inválidas
    df = df[df["prima"] > 0]

    # Filtrar pólizas pagadas
    polizas_pagadas = df[df["estado_pago"] == "PAGADO"]

    # Reporte 1: Total de primas por tipo de seguro
    reporte_primas = (
        polizas_pagadas
        .groupby("tipo_seguro", as_index=False)
        .agg(total_prima=("prima", "sum"))
    )

    # Reporte 2: Cantidad de pólizas por canal
    reporte_canales = (
        df
        .groupby("canal_venta", as_index=False)
        .agg(cantidad_polizas=("id_poliza", "count"))
    )

    # Exportar reportes
    reporte_primas.to_excel("reporte_primas.xlsx", index=False)
    reporte_canales.to_excel("reporte_canales.xlsx", index=False)

    # Resultados finales
    total_primas_pagadas = polizas_pagadas["prima"].sum()
    total_polizas = len(df)

    print("Proceso completado correctamente")
    print(f"Total de primas pagadas: {total_primas_pagadas}")
    print(f"Total de pólizas procesadas: {total_polizas}")


if __name__ == "__main__":
    procesar_polizas("polizas_diarias.xlsx")

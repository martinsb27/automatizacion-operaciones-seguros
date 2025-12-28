import pandas as pd

def generar_archivo_polizas():
    data = {
        "id_poliza": [1001, 1002, 1003, 1004, 1005, 1006],
        "fecha_emision": [
            "2025-01-10",
            "2025-01-10",
            "2025-01-11",
            "2025-01-11",
            "2025-01-12",
            "2025-01-12"
        ],
        "tipo_seguro": [
            "Vida",
            "Salud",
            "Vehicular",
            "Hogar",
            "Vida",
            "Salud"
        ],
        "prima": [1200, 800, 0, 450, 1500, -200],
        "moneda": ["PEN", "PEN", "USD", "PEN", "USD", "PEN"],
        "estado_pago": [
            "PAGADO",
            "PENDIENTE",
            "PAGADO",
            "PAGADO",
            "PAGADO",
            "PENDIENTE"
        ],
        "canal_venta": [
            "Web",
            "Broker",
            "Agencia",
            "Web",
            "Broker",
            "Agencia"
        ]
    }

    df = pd.DataFrame(data)
    df.to_excel("polizas_diarias.xlsx", index=False)

    print("Archivo 'polizas_diarias.xlsx' creado correctamente.")


if __name__ == "__main__":
    generar_archivo_polizas()
# Ejecutar la función para generar el archivo de pólizas
import os
import pandas as pd
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors


def get_project_path():
    """Obtiene la ruta absoluta del proyecto."""
    script_dir = os.path.dirname(os.path.abspath(__file__))  # ruta /src
    project_path = os.path.abspath(os.path.join(script_dir, ".."))
    return project_path


def save_excel_report(df: pd.DataFrame, filename="informe_ventas.xlsx"):
    """Guarda informe en Excel con totales y hojas separadas."""
    project_path = get_project_path()
    output_path = os.path.join(project_path, "reports", filename)

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        # Hoja 1: Datos limpios
        df.to_excel(writer, index=False, sheet_name="Datos Limpios")

        # Hoja 2: Totales por categoría
        resumen_cat = df.groupby("category")["total"].sum().reset_index()
        resumen_cat.to_excel(writer, index=False, sheet_name="Por Categoría")

        # Hoja 3: Totales por fecha
        resumen_fecha = df.groupby("date")["total"].sum().reset_index()
        resumen_fecha.to_excel(writer, index=False, sheet_name="Por Fecha")

    print(f"✔ Archivo Excel generado en: {output_path}")


def save_pdf_report(df: pd.DataFrame, filename="informe_ventas.pdf"):
    """Genera un PDF con tabla y gráfica."""
    project_path = get_project_path()
    output_path = os.path.join(project_path, "reports", filename)

    # --- GRAFICAR ---
    daily_sales = df.groupby("date")["total"].sum()
    plt.figure(figsize=(10, 5))
    daily_sales.plot(kind="bar")
    plt.title("Ventas por Día")
    plt.tight_layout()

    # Guardar la gráfica temporalmente
    graph_path = os.path.join(project_path, "reports", "grafico_temp.png")
    plt.savefig(graph_path)
    plt.close()

    # --- PDF ---
    doc = SimpleDocTemplate(output_path, pagesize=letter)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("Informe de Ventas", styles["Title"]))
    elements.append(Spacer(1, 20))

    # TABLA (primeras 10 filas)
    table_data = [df.columns.tolist()] + df.head(10).values.tolist()

    table = Table(table_data)
    table.setStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.gray),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
    ])

    elements.append(table)
    elements.append(Spacer(1, 20))

    # Añadir gráfica
    from reportlab.platypus import Image
    elements.append(Image(graph_path, width=400, height=200))

    doc.build(elements)

    print(f"✔ Archivo PDF generado en: {output_path}")


if __name__ == "__main__":
    from loader import load_sales
    from cleaner import clean_sales

    df = load_sales("data_raw/ventas.csv")
    df = clean_sales(df)

    save_excel_report(df)
    save_pdf_report(df)

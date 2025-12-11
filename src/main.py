import os
from loader import load_sales
from cleaner import clean_sales
from reporter import save_excel_report, save_pdf_report


def main():
    print("🔄 Iniciando proceso de automatización...")

    # 1. Cargar datos
    print("📥 Cargando archivo de ventas...")
    df = load_sales("data_raw/ventas.csv")
    if df is None:
        print("❌ Error: no se pudo cargar el archivo.")
        return

    # 2. Limpiar datos
    print("🧹 Limpiando datos...")
    df_clean = clean_sales(df)

    # 3. Generar reportes
    print("📊 Generando reportes...")
    save_excel_report(df_clean)
    save_pdf_report(df_clean)

    print("✅ Proceso completado correctamente.")
    print("📁 Los reportes están en la carpeta /reports")


if __name__ == "__main__":
    main()

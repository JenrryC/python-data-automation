import pandas as pd


def clean_sales(df: pd.DataFrame):
    """Limpia y valida los datos del dataframe de ventas."""

    # Copia para evitar modificar el original
    df = df.copy()

    # --- LIMPIEZA ---

    # Asegurar formato de fecha
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Eliminar filas donde la fecha no sea válida
    df = df.dropna(subset=["date"])

    # Convertir números
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

    # Eliminar filas con columnas numéricas inválidas
    df = df.dropna(subset=["quantity", "unit_price"])

    # Cantidades negativas NO deben existir
    df = df[df["quantity"] > 0]

    # Precios negativos tampoco
    df = df[df["unit_price"] > 0]

    # Crear columna total
    df["total"] = df["quantity"] * df["unit_price"]

    # Ordenar por fecha
    df = df.sort_values("date")

    return df


if __name__ == "__main__":
    from loader import load_sales

    df = load_sales("data_raw/ventas.csv")
    cleaned = clean_sales(df)
    print(cleaned.head())

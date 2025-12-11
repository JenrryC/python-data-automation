import pandas as pd
import os


def get_project_path():
    """Obtiene la ruta absoluta del proyecto sin importar desde dónde se ejecute el script."""
    script_dir = os.path.dirname(os.path.abspath(__file__))   # ruta /src
    project_path = os.path.abspath(os.path.join(script_dir, ".."))  # sube a /python-data-automation
    return project_path


def load_sales(relative_path: str):
    """Carga el archivo de ventas con ruta relativa robusta."""
    project_path = get_project_path()
    filepath = os.path.join(project_path, relative_path)

    try:
        df = pd.read_csv(filepath)
        print("Archivo cargado correctamente desde:", filepath)
        return df
    except Exception as e:
        print(f"Error cargando archivo: {e}")
        return None


if __name__ == "__main__":
    df = load_sales("data_raw/ventas.csv")
    print(df.head())

# 🗂️ Sistema de Automatización de Datos Empresariales con Python

Este proyecto implementa un sistema profesional de **automatización de datos**, utilizando Python para:

- Cargar datos de ventas
- Limpiar y validar la información
- Generar reportes automáticos en **Excel** y **PDF**
- Crear gráficos de ventas por día
- Organizar la salida final en una carpeta de reportes
- Ejecutar todo con un solo comando o doble clic

Este tipo de automatización es común en áreas de **BI, Finanzas, Retail, Logística y Backoffice**.

---

## 🚀 Tecnologías utilizadas

- **Python 3.11**
- **Pandas** — Manipulación y limpieza de datos  
- **Matplotlib** — Gráficos  
- **ReportLab** — Generación de reportes PDF  
- **OpenPyXL** — Exportación a Excel  

---

## 📂 Estructura del proyecto

python-data-automation/
│
├── data_raw/ # Archivos de entrada (CSV/Excel)
│ └── ventas.csv
│
├── reports/ # Reportes generados automáticamente
│ ├── informe_ventas.xlsx
│ ├── informe_ventas.pdf
│ └── grafico_temp.png
│
└── src/
├── loader.py # Carga de datos con rutas robustas
├── cleaner.py # Limpieza y validación
├── reporter.py # Generación de Excel + PDF
└── main.py # Orquesta toda la automatización

---

## 📥 1. Ingreso de datos

El archivo inicial se coloca en:

data_raw/ventas.csv


El sistema puede extenderse para incluir múltiples archivos y formatos (CSV, XLSX).

---

## 🧹 2. Limpieza y validación (cleaner.py)

El sistema:

- Convierte fechas a formato estándar  
- Valida tipos numéricos  
- Elimina registros inválidos  
- Remueve cantidades o precios negativos  
- Calcula la columna **total = quantity * unit_price**  
- Ordena los datos por fecha  

Esto garantiza que los reportes se generen con información confiable.

---

## 📊 3. Generación de reportes (reporter.py)

### 🔹 Reporte Excel: `informe_ventas.xlsx`
Incluye:

- Datos limpios  
- Totales por categoría  
- Totales por fecha  
- Tres hojas de trabajo organizadas  

### 🔹 Reporte PDF: `informe_ventas.pdf`
Incluye:

- Título del informe  
- Tabla con las primeras 10 ventas  
- Gráfico de ventas por día  

Ambos archivos quedan en:

reports/

---

## ▶️ 4. Ejecución del sistema completo (main.py)

Ejecutar desde terminal:

python src/main.py


O simplemente haciendo **doble clic** en `main.py`.

---

## 📦 Instalación de dependencias

Instalar librerías:

pip install -r requirements.txt


Contenido de `requirements.txt`:

pandas
matplotlib
reportlab
openpyxl

---

## 📈 Ejemplo de gráfico generado

El sistema genera automáticamente:

reports/grafico_temp.png


Usado dentro del PDF final.

---

## 🎯 Objetivo del proyecto

Este repositorio demuestra habilidades reales en:

- Automatización de procesos empresariales  
- Programación en Python  
- Limpieza de datos (ETL)  
- Generación de informes corporativos  
- Manipulación de Excel y PDF  
- Diseño de pipelines reproducibles  
- Trabajo con rutas robustas en sistemas Windows  

Es ideal para mostrar competencias como **Python Developer**, **Analista de Datos**, **BI** o **Automatización Empresarial**.

---

## 👤 Autor

**Jenrry Claudio Del Sol Tamayo**  
Desarrollador Python — Automatización y Datos  
GitHub: https://github.com/JenrryC

---

## 📜 Licencia

Proyecto de uso libre para fines educativos y profesionales.
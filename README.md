# 🏭 Pipeline ETL — DENUE 2025 (INEGI)

Pipeline ETL orientado a objetos que procesa los datos abiertos del DENUE 2025 del INEGI sobre el Estado de México. Integra más de 800,000 registros reales, ejecuta un proceso de limpieza y normalización, y carga el dataset a MySQL junto con tablas de catálogo. El resultado se visualiza en un dashboard de Power BI.

---

## 🗂️ Estructura del proyecto

```
proyecto-denue-etl/
├── main.py                  # Punto de entrada — menú interactivo
├── etl.py                   # Clase principal con el pipeline ETL
├── .env.example             # Plantilla de variables de entorno
├── requirements.txt         # Librerías necesarias
├── data/
│   ├── denue_inegi_15_1.csv # Archivo fuente parte 1 (no incluido)
│   └── denue_inegi_15_2.csv # Archivo fuente parte 2 (no incluido)
├── images/
│   └── dashboard.png        # Screenshot del dashboard Power BI
└── README.md
```

---

## ⚙️ Flujo de datos

```
denue_inegi_15_1.csv  ─┐
                        ├─► Python ETL (validación + limpieza)
denue_inegi_15_2.csv  ─┘
                              │
                              ▼
                    ┌─────────────────┐
                    │     MySQL       │
                    ├─────────────────┤
                    │ denue_limpio    │  ← tabla principal
                    │ estados_unicos  │  ← catálogo de estados
                    │ giros_economicos│  ← catálogo de giros
                    │ denue_errores   │  ← log de calidad ETL
                    └─────────────────┘
                              │
                              ▼
                    Power BI Dashboard
```

---

## 🔧 Proceso ETL

### Fase 1 — Lectura y validación
- Lectura de los dos archivos CSV del DENUE con pandas
- Verificación de columnas y cantidad de registros por archivo
- Validación de la conexión a la base de datos al iniciar

### Fase 2 — Limpieza y normalización
- Unión de los dos archivos en un solo DataFrame
- Estandarización de texto a mayúsculas y eliminación de espacios
- Detección y conteo de valores nulos por columna
- Eliminación de registros con campos clave vacíos (nombre, giro, estado)
- Validación de coordenadas geográficas dentro del rango de México
- Eliminación de duplicados por clave de establecimiento

### Fase 3 — Carga a SQL
- Carga del DataFrame limpio a MySQL con `to_sql()`
- Generación de tabla de catálogo `estados_unicos` con claves del INEGI
- Generación de tabla de catálogo `giros_economicos` con actividades únicas
- Registro del log de calidad: total cargados vs descartados por tipo de error

### Fase 4 — Dashboard Power BI
- Conexión directa a MySQL desde Power BI Desktop
- KPIs: total de establecimientos, municipios activos, % microempresas, giros únicos, registros descartados
- Distribución por municipio — gráfica de barras horizontal
- Distribución por tamaño de empresa — gráfico de anillo
- Top 15 giros económicos con barra de datos condicional
- Nuevos registros por año de alta — gráfica de columnas
- Treemap de sectores económicos por volumen

---

## 📦 Requisitos

```bash
pip install pandas sqlalchemy python-dotenv openpyxl mysqlclient
```

---


## 🛠️ Stack técnico

| Herramienta | Versión | Uso |
|---|---|---|
| Python | 3.x | Lenguaje principal |
| pandas | 2.x | Procesamiento de datos |
| SQLAlchemy | 2.x | Conexión a base de datos |
| MySQL | 8.0 | Almacenamiento |
| Power BI Desktop | Última | Visualización |
| python-dotenv | — | Variables de entorno |

---

## 📂 Dataset

Los datos provienen del **Directorio Estadístico Nacional de Unidades Económicas (DENUE)** publicado por el INEGI.

- Fuente: [inegi.org.mx](https://www.inegi.org.mx/app/descarga/)
- Versión: Mayo 2025
- Cobertura: Estado de México
- Licencia: Datos abiertos — uso libre con atribución al INEGI

---



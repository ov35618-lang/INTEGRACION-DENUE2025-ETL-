import pandas as pd
from dotenv import load_dotenv
from pathlib import Path
from sqlalchemy import create_engine
import os
class etl_multifuente:
    def __init__(self):
        self.conexion = None

        if self.validar_lectura():
            print("""Conexion a SQL exitosa
    ✅   Cargando datos....""")

        else:
            print("❌ La aplicación no pudo iniciar.")

    def validar_lectura(self):
        load_dotenv()
        denue_v1 = os.getenv('denue_v1')
        denue_v2 = os.getenv('denue_v2')
        url = os.getenv('DATABASE_URL')
        if not Path(denue_v1).exists():
            print(f"El enlace del archivo {denue_v1} no existe o esta mal escrita la ruta.")
            return False
        if not Path(denue_v2).exists():
            print(f"El enlace del archivo {denue_v2} no existe o esta mal escrita la ruta.")
            return False
        try:

            self.denue_v1 = pd.read_csv(denue_v1, encoding='latin1')
            self.denue_v2 = pd.read_csv(denue_v2,encoding='latin1')
            self.engine = create_engine(url)
            if self.conexion is None:
                with self.engine.connect():
                    pass
            return True
        except FileNotFoundError:
            print(f"❌ Error de Seguridad: Verifica el .env.")
            return False
        except Exception as e:
            print(f"⚠️ Error inesperado: {e}")
            return False

    def filtro_datos(self):
        datos_faltantes= []
        datos = pd.concat([self.denue_v1, self.denue_v2],ignore_index=True)

        datos = datos.drop_duplicates()
        print("Filtrando datos...")
        datos =datos.map(lambda x:x.strip().upper() if isinstance(x, str) else x)
        #Extraer filas filtrando solo los datos necesarios
        columnas_criticas = ['id', 'clee', 'nom_estab','nombre_act']
        df_errores = datos[datos[columnas_criticas].isnull().any(axis=1)]
        datos_faltantes.append(df_errores)
        df_limpio = datos.dropna(subset=columnas_criticas)
        #filtrar para usar .fillna
        nombre_columnas =df_limpio.columns
        filtro = [f for f in nombre_columnas if f not in columnas_criticas ]
        df_limpio[filtro] = df_limpio[filtro].fillna('N.A')
        datos_faltantes =pd.DataFrame(datos_faltantes[0])
        datos_faltantes.to_sql(name='denue_errores', con=self.engine, if_exists='append', index=False)
        df_limpio.to_sql('ventas', con=self.engine, if_exists='replace', index=False)
        self.df_limpio = df_limpio
        return "Filtro exitoso, transfiriendo a sql..."
    def columnas(self):
        columna_entidades = self.df_limpio[['cve_ent', 'entidad']]
        columna_entidades = columna_entidades.drop_duplicates()
        columna_entidades.to_sql('estados_unicos', con=self.engine, if_exists='replace', index=False)
        giros_economicos = self.df_limpio[['codigo_act', 'nombre_act']]
        giros_economicos = giros_economicos.drop_duplicates()
        giros_economicos.to_sql('giros_economicos', con=self.engine, if_exists='replace', index=False)
        return "Transfiriendo columnas"

def menu():
    prueba = etl_multifuente()
    prueba.validar_lectura()
    prueba.filtro_datos()
    prueba.columnas()
menu()
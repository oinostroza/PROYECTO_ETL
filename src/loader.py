import pandas as pd
import os
from sqlalchemy import create_engine, text

class Loader:
    def __init__(self, db_config, parquet_path):
        self.url = f"postgresql+psycopg2://{db_config['user']}:{db_config['password']}@{db_config['host']}:{db_config['port']}/{db_config['db']}"
        self.engine = create_engine(self.url)
        self.parquet_path = parquet_path

    def run(self, df_chunk):
        """Carga un trozo de datos aplicando control de duplicados."""
        try:
            query = text("SELECT id_transaccion FROM movimientos_bancarios")
            with self.engine.connect() as conn:
                existentes = pd.read_sql(query, conn)
            
            df_nuevo = df_chunk[~df_chunk['id_transaccion'].isin(existentes['id_transaccion'])]
            
            if not df_nuevo.empty:

                df_nuevo.to_sql('movimientos_bancarios', 
                                self.engine, 
                                if_exists='append', 
                                index=False)
                
                file_exists = os.path.exists(self.parquet_path)
                df_nuevo.to_parquet(
                    self.parquet_path, 
                    engine='fastparquet', 
                    append=file_exists
                )
                
                return len(df_nuevo)
            else:
                return 0

        except Exception as e:
            raise Exception(f"Error en Loader: {str(e)}")

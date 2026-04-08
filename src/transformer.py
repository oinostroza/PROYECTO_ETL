import pandas as pd
import numpy as np

class Transformer:
    def __init__(self):
        self.fx_map = {'CLP': 1.0, 'USD': 950.0, 'EUR': 1020.0}

    def transformar_y_cruzar(self, chunk):
        """Aplica limpieza, interpolación y reglas de negocio al lote."""
        try:
            df = chunk.copy()

            df['fecha'] = pd.to_datetime(df['fecha'])
            df['monto_origen'] = df['monto_origen'].interpolate(method='linear')
            df['tipo_cambio'] = df['moneda'].map(self.fx_map)         
            df['tipo_cambio'] = df['tipo_cambio'].fillna(1.0)
            df['monto_total_clp'] = df['monto_origen'] * df['tipo_cambio']

            df['categoria_riesgo'] = np.where(
                (df['scoring_riesgo'] > 0.8) | (df['monto_total_clp'] > 200000),
                'ALTO',
                'BAJO'
            )

            df['hash_auditoria'] = pd.util.hash_pandas_object(df, index=False).astype(str)

            return df

        except Exception as e:
            raise Exception(f"Error en Transformer: {str(e)}")

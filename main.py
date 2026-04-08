import time
from config import DB_CONFIG, PATHS
from src.extractor import Extractor
from src.transformer import Transformer
from src.loader import Loader
from src.logger import EtlLogger
import pandas as pd

def main():
    log = EtlLogger()
    log.info("🚀 Iniciando proceso ETL Bancario")
    start_time = time.time()
    
    try:

        ldr = Loader(DB_CONFIG, PATHS['output_parquet'])
        ext = Extractor(PATHS['input_csv'], chunk_size=50000)

        trf = Transformer() 

        resumenes_parciales = []
        total_registros_nuevos = 0


        for i, chunk in enumerate(ext.run()):
            chunk_start = time.time()         
            df_limpio = trf.transformar_y_cruzar(chunk)
            
            registros_cargados = ldr.run(df_limpio)
            total_registros_nuevos += registros_cargados
            
            resumen_parcial = df_limpio.groupby('categoria_riesgo')['monto_total_clp'].sum()
            resumenes_parciales.append(resumen_parcial)
            
            duracion_chunk = round(time.time() - chunk_start, 2)
            log.info(f"📦 Lote {i+1}: {registros_cargados} nuevos insertados | Tiempo: {duracion_chunk}s")

        log.info("📉 Generando reporte final...")
        df_resumen_final = pd.concat(resumenes_parciales).groupby(level=0).sum()
        df_resumen_final.to_csv('data/output/reporte_final_pandas.csv')
        
        end_time = round(time.time() - start_time, 2)
        log.info(f"🏁 Finalizado. Total nuevos: {total_registros_nuevos} | Tiempo: {end_time}s")

    except Exception as e:
        log.error(f"❌ Error: {str(e)}")
        raise e

if __name__ == "__main__":
    main()

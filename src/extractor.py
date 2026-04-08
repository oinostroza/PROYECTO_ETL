import pandas as pd

class Extractor:
    def __init__(self, path, chunk_size=50000):
        self.path = path
        self.chunk_size = chunk_size

    def run(self):
        print(f"📂 Extrayendo datos en chunks de {self.chunk_size}...")
        return pd.read_csv(self.path, sep=';', chunksize=self.chunk_size)

import os
import glob
import time
import logging
import pandas as pd

logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] - %(levelname)s - %(message)s'
)
log = logging.getLogger()
class Transform:
    def __init__(self, dir):
        self.dir = dir
        self.csv_tx = []

    def transform_parquet_to_csv(self):
        log.info(f"Mengambil file parquet dari folder {self.dir}")
        parquet_files = glob.glob(os.path.join(self.dir, "*.parquet"), recursive=True)
        zonefile = os.path.join(self.dir, "taxi_zone_lookup.csv")

        if not os.path.exists(zonefile):
            log.error(f"File {zonefile} tidak ditemukan di dalam direktori {self.dir}.")
            return
        
        try:
            log.info(f"Membaca file lookup: {zonefile}")
            zone_df = pd.read_csv(zonefile)
            zone_df.columns = zone_df.columns.str.lower()
        except Exception as e:
            log.error(f"Gagal membaca file lookup {zonefile}: {e}")
            return
        
        log.info(f"mentransformasi {len(parquet_files)} file parquet ke csv")
        time.sleep(0.5)

        for parquet in parquet_files:
            log.info(f"sedang memproses file: {parquet}")
            try:
                df = pd.read_parquet(parquet)
                df.dropna(how='all', inplace=True)
                df.columns = df.columns.str.lower()
                
                df = df.merge(
                zone_df.rename(columns={'locationid': 'pulocationid', 'zone': 'pickup_zone'}),
                on='pulocationid',
                how='left'
            )
                df = df.merge(
                    zone_df.rename(columns={'locationid': 'dolocationid', 'zone': 'dropoff_zone'}),
                    on='dolocationid',
                    how='left'
            )
                base_name = os.path.basename(parquet)
                if "yellow" in base_name:
                    df['taxi_type'] = "yellow"
                elif "green" in base_name:
                    df['taxi_type'] = "green"
                elif "fhv" in base_name:
                    df['taxi_type'] = "fhv"
                else:
                    df['taxi_type'] = "fhvhv"

                date_year = base_name.split("_")[-1].replace(".parquet", "")
                year , month = date_year.split("-")
                df['year_month'] = f"{year}-{month}"

                csv_path = parquet.replace(".parquet", ".csv")
                df.to_csv(csv_path, index=False)
                time.sleep(0.3)
                log.info(f"Berhasil transformasi menjadi: {parquet}.csv")
            except Exception as e:
                log.error(f" Gagal transformasi menjadi {parquet}: {e}")
    
    def agregat(self):
        csv_files = glob.glob(os.path.join(self.dir, "*.csv"), recursive=True)
        zonefile = os.path.join(self.dir, "taxi_zone_lookup.csv")

        if not os.path.exists(zonefile):
            log.error(f"File {zonefile} tidak ditemukan file tersebut didalam direktori {self.dir}.")
            return
        
        log.info(f"terdeteksi {len(csv_files)} file csv dalam folder {self.dir}")
        time.sleep(0.3)
        for csv in csv_files:
            try:
                log.info(f" Membaca file: {csv}")
                df = pd.read_csv(csv, low_memory=False)
                self.csv_tx.append(df)
                log.info(f" Selesai membaca: {csv}")
            except Exception as e:
                log.error(f" Gagal baca {csv}: {e}")
        df_combine = pd.concat(self.csv_tx, ignore_index=True)

        try:
            log.info(f"Membaca file lookup: {zonefile}")
            zone_df = pd.read_csv(zonefile)
            zone_df.columns = zone_df.columns.str.lower()
        except Exception as e:
            log.error(f"Gagal membaca file lookup {zonefile}: {e}")
            return

        log.info("Memulai proses standarisasi date..")
        time.sleep(0.3)
        if 'tpep_pickup_datetime' in df_combine.columns:
            pickup = 'tpep_pickup_datetime'
            dropoff = 'tpep_dropoff_datetime'
        else:
            pickup = 'lpep_pickup_datetime'
            dropoff = 'lpep_dropoff_datetime'

        df_combine[pickup] = pd.to_datetime(df_combine[pickup], errors='coerce')
        df_combine[dropoff] = pd.to_datetime(df_combine[dropoff], errors='coerce')
        df_combine['trip_duration'] = (df_combine[dropoff] - df_combine[pickup]).dt.total_seconds() / 60

        log.info(" Memulai proses agregasi...")
        time.sleep(0.3)
        df_agregat = df_combine.groupby(['vendorid','taxi_type', 'year_month']).agg({
            'passenger_count': 'sum',
            'trip_distance': 'sum',
            'fare_amount': 'sum',
            'trip_duration': 'mean',
            'vendorid': 'count'
        }).rename(columns={
            'vendorid': 'trip_count',
            'trip_duration': 'avg_trip_duration_min'
        }).reset_index()

        try:
            output_path = os.path.join(self.dir, "agg_taxi.csv")
            df_agregat.to_csv(output_path, index=False)
            log.info(f"File {output_path} berhasil disimpan.")
        except Exception as e:
            log.error(f"Gagal menyimpan file {output_path}: {e}")
    
if __name__ == '__main__':
    data = Transform("taxi")
    data.transform_parquet_to_csv()

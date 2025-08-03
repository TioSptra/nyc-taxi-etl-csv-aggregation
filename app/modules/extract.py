import os
import requests
import logging
import time

logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] %(levelname)s - %(message)s')
log = logging.getLogger()


class Downloader:
    def __init__(self, download_dir):
        self.download_dir = download_dir
        os.makedirs(download_dir, exist_ok=True)

    def download(self, url):
        filename = url.split("/")[-1]
        local_path = os.path.join(self.download_dir, filename)
        try:
            log.info(f"Download file: {filename}")
            response = requests.get(url)
            response.raise_for_status()
            if response.content:
                with open(local_path, 'wb') as f:
                    f.write(response.content)
                    time.sleep(0.5)
            log.info(f" Selesai download : {filename}")
        except Exception as e:
            log.error(f"Gagal download {url}: {e}")

    def taxi_downloader(self, taxi_type: str, styear: int, stmonth: int):
        valid_type = ["yellow", "green", "fhv", "fhvhv"]

        if taxi_type not in valid_type:
            log.error(f"Jenis taxi '{taxi_type}' tidak valid. Harus salah satu dari {valid_type}")
            return
        if styear < 2009 or styear > 2025:
            log.error(f"Tahun '{styear}' tidak tersedia. Rentang yang diperbolehkan: 2009–2025.")
            return
        if stmonth < 1 or stmonth > 12:
            log.error(f"Bulan '{stmonth}' tidak valid. Harus antara 1 dan 12.")
            return

        url = "https://d37ci6vzurychx.cloudfront.net/trip-data/{}_tripdata_{}-{:02d}.parquet"
        url = url.format(taxi_type,styear,stmonth)
        try:
            self.download(url)
            return
        except Exception as x:
            log.error(f"Gagal download file: {x}")

if __name__ == '__main__':
    data = Downloader("downloads")
    data.download("https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv")
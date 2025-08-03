from modules.extract import Downloader
from modules.transform import Transform
import argparse
import logging
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] %(levelname)s - %(message)s')
log = logging.getLogger()

def main(args):
    zone = "https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv"
    log.info("Memulai proses download ..")
    downloader = Downloader("taxi")
    downloader.download(zone)
    downloader.taxi_downloader(args.type,args.year,args.month)

    log.info("Memulai proses transformasi & agregasi data...")
    data = Transform("taxi")
    data.transform_parquet_to_csv()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="|Download - Trasform - Agregat| file TLC Trip Record Data")
    parser.add_argument("-t","--type", type=str, help="Jenis taxi availabble: [yellow, green, fhv, fhvhv]")
    parser.add_argument("-y","--year", type=int, help="Tahun available mulai dari 2009 sampai 2025")
    parser.add_argument("-m","--month", type=int, help="Bulan available mulai dari 1 sampai 12")
    args = parser.parse_args()
    main(args)


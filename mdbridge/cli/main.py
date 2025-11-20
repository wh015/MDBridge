import argparse
from mdbridge.reader.csv_reader import CSVReader
from mdbridge.writer.csv_writer import CSVWriter
from mdbridge.adapter.kinorium_adapter import KinoriumAdapter
from mdbridge.adapter.letterboxd_adapter import LetterboxdAdapter

def main():
    parser = argparse.ArgumentParser(description="Convert movie lists between different movie database services")
    parser.add_argument("-i", "--input", required=True, help="Input file name")
    parser.add_argument("-o", "--output", required=True, help="Output file name")
    # parser.add_argument("-s", "--source", choices=["kinorium", "letterboxd"], required=True, help="Source serivce")
    # parser.add_argument("-d", "--destination", choices=["kinorium", "letterboxd"], required=True, help="Destination serivce")
    args = parser.parse_args()

    fieldnames = ["Date", "Name", "Year", "Letterboxd URI", "Rating"]
    reader = CSVReader(args.input, delimiter="\t", encoding="utf-16")
    writer = CSVWriter(args.output, fieldnames)
    src = KinoriumAdapter()
    dst = LetterboxdAdapter()
    dst.deserialize(writer, src.serialize(reader));



if __name__ == "__main__":
    main()

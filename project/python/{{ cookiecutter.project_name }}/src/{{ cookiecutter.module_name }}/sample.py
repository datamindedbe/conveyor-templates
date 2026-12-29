import argparse
import json
import logging
import sys


def main():
    logging.basicConfig(stream=sys.stdout, level=logging.INFO)
    parser = argparse.ArgumentParser(description="{{ cookiecutter.project_name }}")
    parser.add_argument(
        "-d", "--date", dest="date", help="date in format YYYY-mm-dd", required=True
    )
    parser.add_argument(
        "-e", "--env", dest="env", help="environment we are executing in", required=True
    )
    args = parser.parse_args()
    logging.info(f"Using args: {args}")

    run(args.env, args.date)


def run(env: str, date: str):
    """Main ETL script definition.

    :return: None
    """
    # execute ETL pipeline
    data = extract_data(date)
    logging.info(f"Extracted {len(data)} records, now loading them")
    load_data(data, env, date)


def extract_data(date: str) -> list[dict]:
    """Returns some example data, replace this with reading from your own source.

    :param date: The date to get the data for
    :return: The weather data
    """
    return [
        {"date": date, "city": "Leuven", "temperature": 11.5},
        {"date": date, "city": "Brussels", "temperature": 12.1},
        {"date": date, "city": "Antwerp", "temperature": 11.8},
    ]


def load_data(data: list[dict], env: str, date: str):
    """Prints the data, replace this with writing to your own storage.

    :param data: The records to write
    :param env: The environment
    :param date: The date of the data
    :return: None
    """
    body = json.dumps(data)
    print(body)
    # Uncomment the following block and import boto3 to write to s3
    # s3 = boto3.resource("s3")
    # s3_object = s3.Object("DEFAULT_S3", f"raw/weather/ds={date}/weather.json")
    # s3_object.put(Body=body)


if __name__ == "__main__":
    main()

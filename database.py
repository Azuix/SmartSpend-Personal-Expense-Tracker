
import mysql.connector
import configparser
import sys
from pathlib import Path

# Find application directory
if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent

# Read database configuration
config = configparser.ConfigParser()
config_path = BASE_DIR / "config.ini"

if not config.read(config_path):
    raise FileNotFoundError(
        f"Database configuration not found: {config_path}"
    )


def connect_database():

    con = mysql.connector.connect(
        host=config["mysql"]["host"],
        user=config["mysql"]["user"],
        password=config["mysql"]["password"],
        database=config["mysql"]["database"]
    )

    return con

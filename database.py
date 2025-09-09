# import os
# import sqlalchemy
# import databases
# from dotenv import load_dotenv

# load_dotenv()

# # DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./registrations.db")
# DATABASE_URL = "mysql+pymysql://root:@localhost:3306/online_digital"

# database = databases.Database(DATABASE_URL)
# metadata = sqlalchemy.MetaData()

# engine = sqlalchemy.create_engine(
#     DATABASE_URL,
#     connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {},
# )

# database.py
import os
import sqlalchemy
from databases import Database
from urllib.parse import quote_plus

DB_USER = os.getenv("DB_USER", "wdacfesn_onlinedigitalmanoj")
DB_PASS = os.getenv("DB_PASS", "mrac(jFGtELs9#zr")
DB_HOST = os.getenv("DB_HOST", "103.212.121.57")
DB_PORT = int(os.getenv("DB_PORT", 3306))
DB_NAME = os.getenv("DB_NAME", "wdacfesn_onlinedigitalmanoj")

# URL-encode password (important if it contains special chars like #, (), @ etc.)
pwd_escaped = quote_plus(DB_PASS)

DATABASE_URL = f"mysql+pymysql://{DB_USER}:{pwd_escaped}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# optional: print for debug (remove in prod)
# print("DATABASE_URL:", DATABASE_URL)

database = Database(DATABASE_URL)
engine = sqlalchemy.create_engine(DATABASE_URL, pool_pre_ping=True)
metadata = sqlalchemy.MetaData()

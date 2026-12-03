import os

from dotenv import load_dotenv


load_dotenv()

CERM_BASE_URL = os.environ["CERM_BASE_URL"]
CERM_TOKEN_URL = os.environ["CERM_TOKEN_URL"]

CERM_CLIENT_ID = os.environ["CERM_CLIENT_ID"]
CERM_CLIENT_SECRET = os.environ["CERM_CLIENT_SECRET"]

CERM_USERNAME = os.environ["CERM_USERNAME"]
CERM_PASSWORD = os.environ["CERM_PASSWORD"]
import os
from dotenv import load_dotenv

#load environmental variables
load_dotenv()

#database configuration

DB_HOST = os.getenv("DB_HOST","localhost")
DB_PORT  =int(os.getenv("DB_PORT",3306))
DB_USER  =  os.getenv("DB_USER","root")
DB_PASSWORD =os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

#application configuration
APP_NAME = os.getenv("APP_NAME","Employee Department Management System")
LOG_LEVEL= os.getenv("LOG_LEVEL","INFO")
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import url
from dotenv import load_dotenv
from pymysql.constants import CLIENT
import os

load_dotenv()

dbuser = os.getenv("dbuser")
dbpassword = os.getenv("dbpassword")
dbhost = os.getenv("dbhost")
dbport = os.getenv("dbport")
dbname = os.getenv("dbname")

if not all([dbuser, dbpassword, dbhost, dbport, dbname]):
    raise ValueError("Missing one or more database environment variables: dbuser, dbpassword, dbhost, dbport, dbname")

# correct URL format: dialect+driver://user:password@host:port/dbname
db_url = url.make_url(f"mysql+pymysql://{dbuser}:{dbpassword}@{dbhost}:{dbport}/{dbname}")

engine = create_engine(db_url, connect_args={"client_flag": CLIENT.MULTI_STATEMENTS})

session = sessionmaker(bind=engine)

db = session()

# query = text("SELECT * FROM `user`")

# result = db.execute(query)
# users = result.fetchall()

# print(users)

create_table_query = text("""
    CREATE TABLE IF NOT exists users (
  id int primary key auto_increment,
  name varchar(100) NOT NULL,
  email VARCHAR(100) NOT NULL,
  password VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS courses(
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    level VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS enrollments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    userId INT,
    courseId INT,
    FOREIGN KEY (userId) REFERENCES users(id),
    FOREIGN KEY (courseId) REFERENCES courses(id)
);
                          """)


db.execute(create_table_query)
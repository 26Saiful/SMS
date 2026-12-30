from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

STUDENT_URL="postgresql+psycopg2://my_first_student_database_user:S7qObG5b9MRSjhLNEDaxkbVvyrM9KXQJ@dpg-dcqc0bvlot8c73frmuj0-a.oregon-postgres.render.com/my_first_student_database"
engine=create_engine(STUDENT_URL)
sessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base=declarative_base()

# this is new line
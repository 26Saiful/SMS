from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

STUDENT_URL="postgresql+psycopg2://student_database_cdu2_user:O4SrL7lFY15DczABh1kL7M6KEQsuHWqG@dpg-dcq9m9g8v5cc738gemc0-a.oregon-postgres.render.com/student_database_cdu2"
engine=create_engine(STUDENT_URL)
sessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base=declarative_base()


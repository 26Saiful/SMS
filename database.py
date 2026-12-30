from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

STUDENT_URL="mysql+pymysql://root:root@localhost:3306/student_management"
engine=create_engine(STUDENT_URL)
sessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base=declarative_base()


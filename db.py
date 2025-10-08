import os
from sqlalchemy import create_engine, Column, Integer, String, Float, Date
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import date
from dotenv import load_dotenv
import urllib
load_dotenv()

password = urllib.parse.quote_plus(os.getenv('DB_PASSWORD'))
public_ip = os.getenv('PUBLIC_IP')
Base= declarative_base()

connection_string = f"postgresql://postgres:{password}@{public_ip}:5432/postgres"

engine = create_engine(connection_string)

try:
    with engine.connect() as connection:
        print('Sucessfully connected')
except Exception as e:
    print(f'Connection failed: {e}')

class Transaction(Base):
    __tablename__ = 'transactions'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    date = Column(Date, nullable=False)
    amount = Column(Float, nullable=False)
    notes= Column(String(250))

    def __repr__(self):
        return f"<Transaction(id={self.id}, name='{self.name}', date={self.date}, amount={self.amount})>"

Session = sessionmaker(bind=engine)

from sqlalchemy import Column,Integer, BigInteger, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class excel_data_table (Base):
    __tablename__ = "excel_data_table"

    id = Column(Integer,primary_key=True,index=True)
    name = Column(String)
    age = Column(Integer)
    email = Column(String)
    mobile_no = Column(BigInteger)
    created_at = Column(DateTime,default=datetime.utcnow)
    updated_at = Column(DateTime,default=datetime.utcnow,onupdate=datetime.utcnow)
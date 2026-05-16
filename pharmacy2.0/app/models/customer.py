from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, Float, ForeignKey, ColumnElement, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Customer(Base):
  __tablename__ = 'customers'

  id = Column(Integer, primary_key=True, index=True)
  customer_code = Column(String(50), nullable=False, index=True)
  first_name = Column(String(50), nullable=False)
  last_name = Column(String(50), nullable=False)
  email = Column(String(50), nullable=False, index=True)
  phone = Column(String(50), nullable=False, index=True)

  address = Column(Text)
  city = Column(String(50))
  state = Column(String(50))
  zip_code = Column(String(50))
  country = Column(String(50))

  date_of_birth = Column(DateTime)
  gender = Column(String(50))
  blood_group = Column(String(5))
  allergies = Column(JSON)

  chronic_condition = Column(JSON)


from sqlalchemy import Column,Integer,String,Float
from database import Base

class orders(Base):
    id=Column(Integer,primary_key=True,autoincrememt=True)
    customer_name = Column(String,nullbale=False)
    product_code=Column(String,nullbale=False)
    total_amount=Column(Float,nullbale=False)
    status=Column(String,default="")















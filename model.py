from sqlalchemy import Integer, Column,String, Float, Enum, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
import enum

from idk import Base

class RoleEnum(str,enum.Enum):
    customer = "customer"
    admin = "admin"
#enum- fixed set of Values allowed
# enum makes only 2 values valid rest eg banan,superuser are invalid

# 2 tables, user,product

class User(Base):

    __tablename__ = "Users"

    id = Column(Integer, primary_key=True, index=True)
    email: str = Column(String, unique=True, nullable= False)
    hashed_password = Column(String, nullable=False)
    role = Column(Enum(RoleEnum), default=RoleEnum.customer, nullable=False)

class Product(Base):

    __tablename__ = "products"

    id= Column(Integer, primary_key=True, index= True)
    name= Column(String, index=True, nullable=False)
    brand= Column(String, index=True)
    category= Column(String, index=True)
    price = Column(String, nullable=False)
    size = Column(String, nullable=False)
    stock = Column(String, default=0)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

#lmabda- a tiny funtion because datetime.now(timezone.utc) requires an argument
#sqlalchemy calls this lamda, LEARN MORE ABOUT THIS

# Db stores in case of INDEXING as B-Tree strucutue
# for index = true, its for faster searching like all NIke for all matching things
# If category has an index DB uses B-tree structure to go to sneakers section 0(nlogn time instead of 0(n

# for null = true means PRODUCT can be saved without (category)m
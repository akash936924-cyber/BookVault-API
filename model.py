

# # Is file ka main kaam hai Python code ke through Database Tables create karna.




# # Database.py se Base class import kar rahe hain
# from database import Base


# from database import Base

# # SQLAlchemy se required column data types import kar rahe hain
# from sqlalchemy import Column, Integer, String, Boolean


# # Todos naam ka Database Model create kar rahe hain
# # Base ko inherit karne se SQLAlchemy is class ko database table ke roop mein samajhta hai
# class Todos(Base):

#     # Database table ka naam
#     __tablename__ = "todos"

#     # Unique ID: Har Todo ke liye alag ID hogi
#     # primary_key=True means ID primary key hai
#     # index=True means ID par index create hoga
#     id = Column(Integer, primary_key=True, index=True)

#     # Todo ka title store karega
#     title = Column(String)

#     # Todo ka description store karega
#     description = Column(String)

#     # Todo ki priority store karega (Example: 1, 2, 3)
#     priority = Column(Integer)

#     # Todo complete hua hai ya nahi (True / False)
#     complete = Column(Boolean)



# Database se Base import kar rahe hain
from database import Base

# SQLAlchemy column data types
from sqlalchemy import Column, Integer, String, Boolean


# Todos database model
class Todos(Base):

    # PostgreSQL table name
    __tablename__ = "todos"

    # Unique ID
    id = Column(Integer, primary_key=True, index=True)

    # Todo title
    title = Column(String)

    # Todo description
    description = Column(String)

    # Todo priority
    priority = Column(Integer)

    # Todo completion status
    complete = Column(Boolean)

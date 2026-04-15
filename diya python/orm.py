#pip install sqlalchemy pymysql
from sqlalchemy import create_engine,Column,Integer,String,Float
from sqlalchemy.orm import declarative_base,sessionmaker
#mysql orm db
engine = create_engine(
    "mysql+pymysql://root:@localhost/tops",
    echo=True
)
#create_engine fronted - req - orm tool bridge db

Base = declarative_base()

class Employee(Base):
    __tablename__ = "employee"

    id = Column(Integer,primary_key=True)
    name = Column(String(50))
    department = Column(String(50))
    salary = Column(Float)


Base.metadata.create_all(engine)
#session - transaction
Session = sessionmaker(bind=engine)
session = Session()

emp = Employee(name="Divya",department="hr",salary=50000)
session.add(emp)
session.commit()

for e in session.query(Employee).all():
    print(e.name,e.department,e.salary)

emp=session.query(Employee).filter(Employee.name=="Divya").first()
emp.salary=60000
session.commit() 

from decimal import Decimal
import json

from sqlalchemy import Column, ForeignKey, Integer, Numeric, Table, create_engine, delete, select, text
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship, selectinload


engine = create_engine('sqlite:///online_shop.db')



class Base(DeclarativeBase):
    pass

products_categories=Table(
    'products_categories',
    Base.metadata,
    Column('product_id',Integer,ForeignKey('products.id')),
    Column('category_id',Integer,ForeignKey('categories.id'))
)

class Product(Base):
    __tablename__='products'
    
    id:Mapped[int]=mapped_column(primary_key=True)
    nomi:Mapped[str]
    narxi:Mapped[Decimal]=mapped_column(Numeric(precision=10,scale=2))
    miqdori:Mapped[int]
    
    categories:Mapped[list['Category']]=relationship(secondary=products_categories,back_populates='products')

class Category(Base):
    __tablename__='categories'
    
    id:Mapped[int]=mapped_column(primary_key=True)
    nomi:Mapped[str]
    description:Mapped[str]
    
    products:Mapped[list['Product']]=relationship(secondary=products_categories,back_populates='categories')

Base.metadata.create_all(bind=engine)

def load_initial_data():
    with open('products.json','r') as p_file:
        products=json.load(p_file)
        
    with open('categories.json','r') as c_file:
        categories=json.load(c_file)
        
    with open('products_categories.json','r') as pc_file:
        products_categories_data=json.load(pc_file)
    
    with Session(engine) as session:
        session.execute(delete(products_categories))
        session.execute(delete(Product))
        session.execute(delete(Category))

        products_objects=[
            Product(
                nomi=product['nomi'],
                narxi=product['narxi'],
                miqdori=product['miqdori']
            ) for product in products
        ]
    
        categories_objects=[
            Category(
                nomi=category['nomi'],
                description=category['description']
            ) for category in categories
        ]
        
        session.add_all(products_objects)
        session.add_all(categories_objects)
        
        session.flush()
        
        session.execute(products_categories.insert(), products_categories_data)
        
        session.commit()
load_initial_data()
def q1():
    with Session(engine) as session:
        stmt=select(Product).options(selectinload(Product.categories))
        
        res=session.execute(stmt).scalars().all()
        
        for item in res:
            category_names=[c.nomi for c in item.categories]
            print(item.nomi, category_names,sep=" | ")
# q1()

def q2():
    with Session(engine) as session:
        stmt=select(Category).options(selectinload(Category.products))
        
        res=session.execute(stmt).scalars().all()
        
        for item in res:
            product_names=[c.nomi for c in item.products]
            print(item.nomi, product_names,sep=" | ")
# q2()

def q3(category_name):
    with Session(engine) as session:
        stmt=select(Category).options(selectinload(Category.products)).where(Category.nomi==category_name)
        
        res=session.execute(stmt).scalars().all()
        
        for item in res:
            product_names=[c.nomi for c in item.products]
            print(item.nomi, product_names,sep=" | ")
# q3('Kompyuterlar')

def q4(product_name):
    with Session(engine) as session:
        stmt=select(Product).options(selectinload(Product.categories)).where(Product.nomi==product_name)
        
        res=session.execute(stmt).scalars().all()
        
        for item in res:
            product_names=[c.nomi for c in item.categories]
            print(item.nomi, product_names,sep=" | ")
q4('Asus ROG Strix Noutbuk')
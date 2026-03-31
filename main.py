import json

import sqlalchemy
from sqlalchemy.orm import sessionmaker

from models import create_tables, Publisher, Shop, Book, Stock, Sale

DSN = 'postgresql://postgres:A12345a@localhost:5432/shop_db'
engine = sqlalchemy.create_engine(DSN)
create_tables(engine)



Session = sessionmaker(bind=engine)
session = Session()

create_tables(engine)

with open('tests_data.json', 'r') as fd:
    data = json.load(fd)

for record in data:
    model = {
        'publisher': Publisher,
        'shop': Shop,
        'book': Book,
        'stock': Stock,
        'sale': Sale,
    }[record.get('model')]
    session.add(model(id=record.get('pk'), **record.get('fields')))
session.commit()

def sale_list():
    search = input('Введите имя издателя: ')
    if search.isnumeric():
        results = session.query(Book.title, Shop.name, Sale.price, Sale.date_sale) \
            .join(Publisher, Publisher.id == Book.publisher_id) \
            .join(Stock, Stock.book_id== Book.id) \
            .join(Shop, Shop.id == Stock.shop_id) \
            .join(Sale, Sale.stock_id == Stock.id) \
            .filter(Publisher.id == int(search)).all()
        for book, shop, price, date in results:
            print(f'{book: <40} | {shop: <10} | {price: <10} | {date.strftime("%Y-%m-%d")}')
    else:
        results = session.query(Book.title, Shop.name, Sale.price, Sale.date_sale) \
            .join(Publisher, Publisher.id == Book.publisher_id) \
            .join(Stock, Stock.book_id == Book.id) \
            .join(Shop, Shop.id == Stock.shop_id) \
            .join(Sale, Sale.stock_id == Stock.id) \
            .filter(Publisher.name.like(f'%{search}%')).all()
        for book, shop, price, date in results:
            print(f'{book: <40} | {shop: <10} | {price: <10} | {date.strftime("%Y-%m-%d")}')

if __name__ == '__main__':
    sale_list()

session.close()




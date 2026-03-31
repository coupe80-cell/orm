import sqlalchemy as sq
from sqlalchemy.orm import declarative_base, relationship


Base = declarative_base()


# Класс Publisher (Издательство)
class Publisher(Base):
    __tablename__ = 'publisher'

    id = sq.Column(sq.Integer, primary_key=True)
    name = sq.Column(sq.String(100), nullable=False, index=True)

    def __str__(self):
        return f'{self.id}: {self.name}'

    # Связь с книгами (один-издатель-к-многим-книгам)
    book = relationship('Book', back_populates='publisher')


# Класс Book (Книга)
class Book(Base):
    __tablename__ = 'book'

    id = sq.Column(sq.Integer, primary_key=True)
    title = sq.Column(sq.String(255), nullable=False, index=True)
    publisher_id = sq.Column(sq.Integer, sq.ForeignKey('publisher.id'), nullable=False)

    # Связь с издательством (многие-книги-к-одному-издателю)
    publisher = relationship('Publisher', back_populates='book')

    # Связь со складскими остатками (одна-книга-к-многим-остаткам)
    stock = relationship('Stock', back_populates='book')


# Класс Shop (Магазин)
class Shop(Base):
    __tablename__ = 'shop'

    id = sq.Column(sq.Integer, primary_key=True)
    name = sq.Column(sq.String(100), nullable=False, index=True)

    # Связь со складскими остатками (один-магазин-к-многим-остаткам)
    stock = relationship('Stock', back_populates='shop')


# Класс Stock (Складские остатки)
class Stock(Base):
    __tablename__ = 'stock'

    id = sq.Column(sq.Integer, primary_key=True)
    book_id = sq.Column(sq.Integer, sq.ForeignKey('book.id'), nullable=False)
    shop_id = sq.Column(sq.Integer, sq.ForeignKey('shop.id'), nullable=False)
    count = sq.Column(sq.Integer, nullable=False, default=0)

    # Связь с книгой (многие-остатки-к-одной-книге)
    book = relationship('Book', back_populates='stock')

    # Связь с магазином (многие-остатки-к-одному-магазину)
    shop = relationship('Shop', back_populates='stock')

    # Связь с продажами (один-остаток-к-многим-продажам)
    sale = relationship('Sale', back_populates='stock')


# Класс Sale (Продажа)
class Sale(Base):
    __tablename__ = 'sale'

    id = sq.Column(sq.Integer, primary_key=True)
    price = sq.Column(sq.Numeric(10, 2), nullable=False)
    date_sale = sq.Column(sq.DateTime, nullable=False)
    stock_id = sq.Column(sq.Integer, sq.ForeignKey('stock.id'), nullable=False)
    count = sq.Column(sq.Integer, nullable=False)

    # Связь со складским остатком (многие-продажи-к-одному-остатку)
    stock = relationship('Stock', back_populates='sale')

# Функция создания таблиц
def create_tables(engine):
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
from sqlalchemy.exc import IntegrityError
from conftest import Product

# Inline service functions

def create_product(db, name, price, category, stock_quantity=0, description=""):
    product = Product(name=name, price=price, category=category,
                      stock_quantity=stock_quantity, description=description)
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

def test_create_product_valid(db):
    product = create_product(db, "Widget", 29.99, "Tools", 10)
    assert product.id is not None
    assert product.name == "Widget"
    assert product.price == 29.99
    assert product.category == "Tools"
    assert product.stock_quantity == 10


def test_create_product_missing_name(db):
    try:
        create_product(db, None, 29.99, "Tools", 10)
    except IntegrityError:
        assert True
    else:
        assert False


def test_create_product_duplicate_name(db):
    create_product(db, "Gadget", 19.99, "Electronics", 5)
    try:
        create_product(db, "Gadget", 19.99, "Electronics", 5)
    except IntegrityError:
        assert True
    else:
        assert False


def test_update_product_stock(db):
    product = create_product(db, "Device", 49.99, "Gadgets", 20)
    product.stock_quantity = 15
    db.commit()
    db.refresh(product)
    assert product.stock_quantity == 15


def test_deactivate_product(db):
    product = create_product(db, "Appliance", 99.99, "Home", 30)
    product.is_active = False
    db.commit()
    db.refresh(product)
    assert not product.is_active
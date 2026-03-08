from sqlalchemy.exc import IntegrityError
from conftest import Order, Customer, Product

# Inline service functions

def create_order(db, customer_id, total_price, status):
    order = Order(customer_id=customer_id, total_price=total_price, status=status)
    db.add(order)
    db.commit()
    db.refresh(order)
    return order

def test_create_order_valid(db):
    customer = Customer(first_name="Test", last_name="User", email="test.user@example.com")
    db.add(customer)
    db.commit()
    db.refresh(customer)

    order = create_order(db, customer.id, 100.0, "pending")
    assert order.id is not None
    assert order.customer_id == customer.id
    assert order.total_price == 100.0
    assert order.status == "pending"


def test_create_order_invalid_customer(db):
    try:
        create_order(db, 999, 100.0, "pending")
    except IntegrityError:
        assert True
    else:
        assert False


def test_update_order_status(db):
    customer = Customer(first_name="Test", last_name="User", email="test.user2@example.com")
    db.add(customer)
    db.commit()
    db.refresh(customer)

    order = create_order(db, customer.id, 200.0, "pending")
    order.status = "completed"
    db.commit()
    db.refresh(order)
    assert order.status == "completed"


def test_order_total_price_calculation(db):
    product = Product(name="Gadget", price=20.0, category="Electronics", stock_quantity=100)
    db.add(product)
    db.commit()
    db.refresh(product)

    customer = Customer(first_name="Test", last_name="User", email="test.user3@example.com")
    db.add(customer)
    db.commit()
    db.refresh(customer)

    order = create_order(db, customer.id, product.price * 5, "pending")
    assert order.total_price == 100.0
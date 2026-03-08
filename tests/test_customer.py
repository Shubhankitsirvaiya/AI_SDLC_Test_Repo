from sqlalchemy.exc import IntegrityError
from conftest import Customer

# Inline service functions

def create_customer(db, first_name, last_name, email, phone=None):
    customer = Customer(first_name=first_name, last_name=last_name, email=email, phone=phone)
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer

def test_create_customer_valid(db):
    customer = create_customer(db, "John", "Doe", "john.doe@example.com")
    assert customer.id is not None
    assert customer.first_name == "John"
    assert customer.last_name == "Doe"
    assert customer.email == "john.doe@example.com"


def test_create_customer_missing_email(db):
    try:
        create_customer(db, "Jane", "Doe", None)
    except IntegrityError:
        assert True
    else:
        assert False


def test_create_customer_duplicate_email(db):
    create_customer(db, "Alice", "Smith", "alice.smith@example.com")
    try:
        create_customer(db, "Bob", "Smith", "alice.smith@example.com")
    except IntegrityError:
        assert True
    else:
        assert False


def test_update_customer_email(db):
    customer = create_customer(db, "Charlie", "Brown", "charlie.brown@example.com")
    customer.email = "charlie.b@example.com"
    db.commit()
    db.refresh(customer)
    assert customer.email == "charlie.b@example.com"
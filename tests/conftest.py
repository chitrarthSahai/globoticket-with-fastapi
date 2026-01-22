#conftest.py is a special file used by pytest to define fixtures and setup code that can be shared across multiple test files.

import sqlalchemy
from datetime import date
from sqlalchemy.orm import Session
import pytest
from fastapi.testclient import TestClient

from globoticket.api import app, get_session
from globoticket.models import Base, DBCategory, DBEvent

#create test db engine in sqlalchemy
test_db = sqlalchemy.create_engine("sqlite+pysqlite:///:memory:", connect_args={"check_same_thread": False}, echo=True)

#Create a new sessionmaker bound to the test database, this will be used to create sessions for interacting with the test database.
test_sessionmaker = sqlalchemy.orm.sessionmaker(bind=test_db)

def setup_test_db():
    """Sets up the test database with initial data."""
    Base.metadata.create_all(bind=test_db)
    session = Session(test_db)
    category = DBCategory(name="Test Category")
    event = DBEvent(product_code="123456", date=date(2024, 12, 31), price=50.00, category=category)
    session.add(category)
    session.add(event)
    session.commit()
    session.close()

def get_test_session():
    """Provides a database session for testing. Runs once for every tests that uses the test database."""
    setup_test_db()
    session = test_sessionmaker()
    try:
        yield session
    finally:
        session.close()
        #Clean up the database after each test
        Base.metadata.drop_all(bind=test_db)

#Now let's create the fixture that will override the get_session dependency in the API module. This is called a pytest fixture.
@pytest.fixture()
def client():
    """Provides a TestClient that uses the test database."""
    app.dependency_overrides[get_session] = get_test_session
    with TestClient(app) as test_client:
        yield test_client
    del app.dependency_overrides[get_session]


# Now any test that uses the 'client' fixture will have access to a TestClient that interacts with the in-memory test database. We don't have to create Starlette/FastAPI test client and just reference client fixture.
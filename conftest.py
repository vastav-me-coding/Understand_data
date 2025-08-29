import pytest
from app import create_app, ods_db
from open_alchemy import models
from config import Config
from datetime import date

@pytest.fixture(scope='module')
def test_client():
    #get config
    local_config = Config()
    # Call the application factory function to construct a Flask application
    flask_app = create_app(local_config).app

    # Create a test client using the Flask application configured for testing
    with flask_app.test_client() as testing_client:
        # Establish an application context
        with flask_app.app_context():
            yield testing_client  # this is where the testing happens!


@pytest.fixture(scope='module')
def init_database(test_client):
    # Create the database and the database table
    ods_db.ods_db.create_all()

    #prepare data
    #prepare_data()

    # Commit the changes
    #ods_db.ods_db.session.commit()

    yield  # this is where the testing happens!

    ods_db.ods_db.drop_all()


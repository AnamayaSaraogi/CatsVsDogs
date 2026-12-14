
import os
import tempfile

# Use a separate temporary database for testing.
fd, test_db = tempfile.mkstemp()
os.close(fd)
os.environ["DB_PATH"] = test_db

import pytest
from app import app, initialize_database, get_votes, DB_PATH


@pytest.fixture
def client():
    initialize_database()

    with app.test_client() as client:
        yield client

    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)


def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"cat" in response.data.lower()
    assert b"dog" in response.data.lower()


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "healthy"}


def test_cat_vote(client):
    response = client.post("/vote/cat")
    assert response.status_code == 302
    assert get_votes()["cat"] == 1


def test_dog_vote(client):
    response = client.post("/vote/dog")
    assert response.status_code == 302
    assert get_votes()["dog"] == 1


def test_invalid_vote(client):
    response = client.post("/vote/elephant")
    assert response.status_code == 400
    assert response.data == b"Invalid vote"

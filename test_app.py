import os
import tempfile
import pytest

@pytest.fixture()
def client():
    db_fd, db_path = tempfile.mkstemp()
    os.environ["DATABASE_PATH"] = db_path

    # Import after setting DATABASE_PATH so the app uses the test database.
    import importlib
    import app as app_module
    importlib.reload(app_module)
    app_module.app.config.update(TESTING=True, SECRET_KEY="test-secret")

    with app_module.app.test_client() as client:
        yield client

    os.close(db_fd)
    os.unlink(db_path)
    os.environ.pop("DATABASE_PATH", None)

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "ok"}

def test_add_employee(client):
    response = client.post("/employees", data={
        "name": "Ajay Kumar",
        "email": "ajay@example.com",
        "role": "DevOps Intern"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Ajay Kumar" in response.data

import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app(str(tmp_path / 'test.db'))
    app.config['TESTING'] = True
    return app.test_client()


def add(client):
    return client.post('/add', data={'name': 'Ali', 'email': 'ali@example.com', 'program': 'BSE'}, follow_redirects=True)


def test_view(client):
    assert b'No students registered' in client.get('/').data


def test_add(client):
    assert b'Ali' in add(client).data


def test_update(client):
    add(client)
    response = client.post('/update/1', data={'name': 'Sara', 'email': 'sara@example.com', 'program': 'BSCS'}, follow_redirects=True)
    assert b'Sara' in response.data and b'Ali' not in response.data


def test_delete(client):
    add(client)
    assert b'No students registered' in client.post('/delete/1', follow_redirects=True).data


def test_invalid(client):
    assert client.post('/add', data={}).status_code == 400


def test_health(client):
    assert client.get('/health').json == {'status': 'ok'}

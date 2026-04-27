from src.app.main import app


def test_title():
    assert app.title == 'Distributed Training Control Plane'

from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]

def test_cities_spain():
    """
    Test the /countries/Spain/cities endpoint.

    This test verifies that the endpoint returns a list of cities for Spain.
    It expects a 200 status code and a non-empty list of city names.
    Edge case: If Spain is not present in the data, this test will fail.
    """
    response = client.get("/countries/Spain/cities")
    assert response.status_code == 200
    cities = response.json()
    assert isinstance(cities, list)
    assert len(cities) > 0  # Expect at least one city for Spain
    # Optionally, check for known cities if the dataset is stable
    assert "Seville" in cities

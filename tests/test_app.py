import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from app import create_app


def test_home_page_loads():
    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        response = client.get("/")

        assert response.status_code == 302
        assert response.location == "/login"
        assert response.status_code == 200
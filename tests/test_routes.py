from app import create_app

def test_home_page():
    app = create_app()
    app.config.update(TESTING=True, WTF_CSRF_ENABLED=False,
                      SQLALCHEMY_DATABASE_URI="sqlite://")
    with app.app_context():
        from database.db import db
        db.create_all()
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200

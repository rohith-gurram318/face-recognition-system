from app import create_app
from database.db import db
from database.models import Person

def test_person_model():
    app = create_app()
    app.config.update(TESTING=True, SQLALCHEMY_DATABASE_URI="sqlite://")
    with app.app_context():
        db.create_all()
        person = Person(person_code="TEST-1", full_name="Test User", consent_given=True)
        db.session.add(person)
        db.session.commit()
        assert Person.query.count() == 1

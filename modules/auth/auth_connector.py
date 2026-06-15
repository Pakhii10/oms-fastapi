from database.models import User


def get_user_by_username(db, username):
    return db.query(User).filter(
        User.username == username
    ).first()


def get_user_by_email(db, email):
    return db.query(User).filter(
        User.email == email
    ).first()


def create_user(db, user):
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
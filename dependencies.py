from models import db
from sqlalchemy.orm import sessionmaker

def get_session():
    session = None
    try:
        Session = sessionmaker(bind=db, autocommit=False)
        session = Session() # Representa a minha sessão aberta
        # Generator
        yield session
    finally:
        if session is not None: 
            session.close()
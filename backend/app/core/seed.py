from app.core.database import Base, engine, SessionLocal
from app.models.models import Provider, Environment, Budget, Alert
from datetime import datetime

def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(Provider).count()==0:
            db.add_all([
                Provider(name="DigitalOcean", type="cloud", status="active"),
                Provider(name="GitHub", type="cicd", status="active"),
                Provider(name="Kubernetes", type="orchestration", status="active"),
                Provider(name="Docker", type="container", status="active"),
            ])
        if db.query(Environment).count()==0:
            db.add_all([
                Environment(name="PROD", color="#10b981"),
                Environment(name="UAT", color="#f59e0b"),
                Environment(name="DEV", color="#3b82f6"),
            ])
        db.commit()
        print("Seeded")
    finally:
        db.close()

if __name__=="__main__":
    seed()

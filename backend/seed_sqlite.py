
import json
from sqlalchemy.orm import Session
import models
from database import SessionLocal, engine

def seed_data():
    # Create tables
    models.Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # 1. Seed Locations
        if not db.query(models.Location).first():
            print("Seeding locations...")
            locations = [
                models.Location(name='Admin Block', latitude=14.4447309, longitude=75.9014268),
                models.Location(name='Main gate', latitude=14.4451595, longitude=75.9003362),
                models.Location(name='CSE Block', latitude=14.4449734, longitude=75.9012231),
                models.Location(name='ECE Block', latitude=14.4443789, longitude=75.9014354),
                models.Location(name='Central Library', latitude=14.4448529, longitude=75.9017306),
                models.Location(name='Parking Area', latitude=14.4441130, longitude=75.9017395),
                models.Location(name='Information Science', latitude=14.4439236, longitude=75.9022051),
                models.Location(name='CME Circle', latitude=14.4442918, longitude=75.9034410),
                models.Location(name='Civil Block', latitude=14.4445809, longitude=75.9032047),
                models.Location(name='Mechanical Block', latitude=14.4449696, longitude=75.9032034),
                models.Location(name='Electrical Block', latitude=14.4453037, longitude=75.9032076),
                models.Location(name='Canteen', latitude=14.4445081, longitude=75.9039198),
                models.Location(name='SSM cultural Centre', latitude=14.4446524, longitude=75.9045481),
                models.Location(name='BIET Back Gate', latitude=14.4443799, longitude=75.9052491),
                models.Location(name='Cricket Ground', latitude=14.4438879, longitude=75.9043641),
                models.Location(name='FootBall Ground', latitude=14.4449863, longitude=75.9025028),
                models.Location(name='Textile Block', latitude=14.4439765, longitude=75.9029515)
            ]
            db.add_all(locations)
            db.commit()
        else:
            print("Locations already exist.")

        # 2. Seed Routes
        if not db.query(models.Route).first():
            print("Seeding routes...")
            routes = [
                models.Route(
                    name='Main Gate to Back Gate',
                    path_json=json.dumps([
                        [14.4451999, 75.9003404], 
                        [14.4451581, 75.9008291], 
                        [14.4447106, 75.9010832], 
                        [14.4442125, 75.9012065], 
                        [14.4442767, 75.9017676], 
                        [14.4442949, 75.9022345], 
                        [14.4443075, 75.9029831], 
                        [14.4443165, 75.9034419], 
                        [14.4443307, 75.9039066], 
                        [14.4443639, 75.9046451], 
                        [14.4443866, 75.9052382]
                    ])
                ),
                models.Route(
                    name='Main to CME circle',
                    path_json=json.dumps([
                        [14.4451765, 75.9008465], 
                        [14.4453759, 75.9019910], 
                        [14.4455933, 75.9034368], 
                        [14.4453076, 75.9034396], 
                        [14.4449498, 75.9034397], 
                        [14.4445639, 75.9034055], 
                        [14.4443345, 75.9034146]
                    ])
                ),
                models.Route(
                    name='Quiet Path',
                    path_json=json.dumps([
                        [14.4453828, 75.9020011], 
                        [14.4443001, 75.9020832]
                    ])
                ),
                models.Route(
                    name='Parking to Central Library',
                    path_json=json.dumps([
                        [14.4442807, 75.9017386], 
                        [14.4446962, 75.9017084]
                    ])
                )
            ]
            db.add_all(routes)
            db.commit()
        else:
            print("Routes already exist.")

        print("Seeding completed successfully.")

    except Exception as e:
        print(f"Error seeding database: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()

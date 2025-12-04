from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models
from auth import auth

def ensure_admin():
    db = SessionLocal()
    try:
        # Check if admin exists
        admin_email = "admin@example.com"
        user = db.query(models.User).filter(models.User.email == admin_email).first()
        
        if user:
            print(f"User {admin_email} exists.")
            if user.role != "admin":
                print(f"Updating {admin_email} to admin role.")
                user.role = "admin"
                db.commit()
            else:
                print(f"User {admin_email} is already an admin.")
        else:
            print(f"Creating admin user {admin_email}...")
            hashed_password = auth.get_password_hash("admin123")
            new_admin = models.User(
                name="System Admin",
                email=admin_email,
                password_hash=hashed_password,
                role="admin"
            )
            db.add(new_admin)
            db.commit()
            print(f"Admin user created. Email: {admin_email}, Password: admin123")
            
    except Exception as e:
        print(f"Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    ensure_admin()

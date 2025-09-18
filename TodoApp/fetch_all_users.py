from database import SessionLocal
from models import Todos,Users

db = SessionLocal()

users = db.query(Users).all()

for user in users:
    print(
        f"ID: {user.id}, Username: {user.username}, "
        f"Email: {user.email}, Role: {user.role}, Active: {user.is_active}"
    )
    
    # print(
    #     f"{user.title}  {user.description} "
    #     f" {user.priority} {user.complete}  {user.owner_id}"
    # )

db.close()


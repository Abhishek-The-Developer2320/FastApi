from sqlalchemy.orm import Session
import models
from database import SessionLocal

# Sample todos to insert
todos_to_insert = [
    {"title": "Buy groceries", "description": "Milk, eggs, bread", "priority": 2, "complete": False},
    {"title": "Learn FastAPI", "description": "Build API with SQLite", "priority": 1, "complete": False},
    {"title": "Read a book", "description": "Python programming book", "priority": 3, "complete": True},
]

# Open a database session
db: Session = SessionLocal()

# Insert todos
for t in todos_to_insert:
    todo = models.Todos(**t)
    db.add(todo)

# Commit all at once
db.commit()

print(f"Inserted {len(todos_to_insert)} todos!")

# Close session
db.close()

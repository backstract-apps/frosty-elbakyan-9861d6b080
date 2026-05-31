

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-83c508d506f54ff8a2b4a0f2eb06a21a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODAxOTQyNTksInAiOnsicm9hIjp7Im5zIjpbIjAxOWU3YmQ4LWE3MDEtNzU2Yy04NWJjLWI1MDBiMzk5NWVkOSJdfSwicnciOnsibnMiOlsiMDE5ZTdiZDgtYTcwMS03NTZjLTg1YmMtYjUwMGIzOTk1ZWQ5Il19fSwicmlkIjoiM2MzYzU5ZWUtOWM4My00YTNmLWI3NTMtNjcwOTM4NjIxMTIzIn0.xwLB2_S7mUfOLL95qXv2rjWdKmITfwRWehS66vPNBRQo8W5Wup_hdw7zZSWAw3gutSu3aVMUv8IsCkcCshThAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


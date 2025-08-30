from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import init_db, SessionLocal
import models, schemas

app = FastAPI(title= "Blog API", description= "A simple blog API where users can create, view, and edit their post")

init_db()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Blog API!"}

#USERS

@app.get("/users/", response_model= schemas.UserBase)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = models.User(
        username = user.email.split("@")[0],
        email = user.email,
        password = user.password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.get("/user/{user_id}", response_model= schemas.UserBase)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User. id == user_id).first()
    if not user:
        raise HTTPException(status_code= 404, detail = "User not found")
    return user

#BLOGS

@app.get("/blogs/", response_model= schemas.BlogBase)
def create_blog(blog: schemas.BlogCreate, db: Session = Depends(get_db)):
    db_blog = models.Blog_post(
        title = blog.title,
        body = blog.content
    )   
    db.add(db_blog)
    db.commit()
    db.refresh(db_blog)
    return db_blog

@app.get("/blogs/{blog  _id}", response_model= schemas.BlogBase)
def get_blog(blog_id: int, db: Session = Depends(get_db)):
    blog = db.query(models.Blog_post).filter(models.Blog_post. id == blog_id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    return blog
from ..import models
from ..schemas import PostCreate, PostVoteResponse, PostResponse
from ..database import get_db
from fastapi import Depends, APIRouter, HTTPException, status, Response
from typing import List
from sqlalchemy import func
from typing import Optional
from sqlalchemy.orm import Session
from ..oauth2 import get_current_user

router = APIRouter(
    prefix="/posts",
    tags=['posts']
    )

@router.get("/", response_model=List[PostVoteResponse])
def get_posts(db: Session = Depends(get_db), current_user: int = Depends(get_current_user),
               limit: int = 10, skip: int = 0, search: Optional[str] = ""):
    # cursor.execute("""SELECT * FROM posts""")
    # posts = cursor.fetchall()
    # posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()

    posts = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(
        models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
    return [
    {
        "post": post,
        "votes": votes
    }
    for post, votes in posts
    ]   


@router.post("/", response_model=PostResponse)
def create_posts(new_post : PostCreate, db: Session = Depends(get_db), current_user : int = Depends(get_current_user)):
    # cursor.execute("""INSERT INTO posts ("Title", "Content", "Published") VALUES (%s, %s, %s) Returning *""", (new_post.title, new_post.content, new_post.published))
    # new_one = cursor.fetchone()
    # conn.commit()

    # new_one = models.Post(title = new_post.title, content = new_post.content, published = new_post.published) Instead of this we can use below

    print(f"User Email: {current_user.email}")
    new_one = models.Post(owner_id = current_user.id, **new_post.model_dump())
    db.add(new_one)
    db.commit()
    db.refresh(new_one)
    return new_one

@router.delete("/{id}")
def delete_post(id: int, db: Session = Depends(get_db), current_user : int = Depends(get_current_user)):

    post_query = db.query(models.Post).filter(models.Post.id == id)

    post = post_query.first()
    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = f"The post with id: {id} does not exist")
    
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail = "Not authorized to perform the requested action")
    
    post_query.delete(synchronize_session=False)
    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)

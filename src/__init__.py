from fastapi import FastAPI
from contextlib import asynccontextmanager
from src.db.main import initdb
from src.books.routes import book_router
from src.auth.routers import auth_router
from src.middleware import register_middleware
from src.reviews.routes import review_router
from src.tag.routes import tags_router
from src.errors import register_all_errors  
VERSION = "v1"


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 Server is starting...")
    await initdb()
    yield
    print("🛑 Server is shutting down...")


app = FastAPI(
    title="Bookly",
    description="A REST API for a book review web service",
    version=VERSION,
    # lifespan=lifespan,
)

register_all_errors(app) 

register_middleware(app)  

app.include_router(book_router, prefix=f"/api/{VERSION}/books", tags=["Books"])
app.include_router(auth_router, prefix=f"/api/{VERSION}/auth", tags=["Auth"])
app.include_router(review_router, prefix=f"/api/{VERSION}/reviews", tags=["Reviews"])
app.include_router(tags_router, prefix=f"/api/{VERSION}/tags", tags=["tags"])

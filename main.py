from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware # every request goes through this
from sqlalchemy.orm import Session
from typing import Optional

from idk import Base, engine, get_db
from model import User, Product, RoleEnum
from schema import UserCreate, UserOut, LoginRequest, Token, ProductCreate, ProductOut
from secure import hash_password, verify_password, access_token
from dependecies import get_curr_user, require_admin

Base.metadata.create_all(bind=engine)
# execute at startup, if user not created based on column def it creates,
# loops through every table class inherited from Base User,
# product defined in model.py and creates that table in the DB ,if it not there,if tables already exist this does nothing

app = FastAPI(title="ShoeStore API")
# creatinf application object, uvicorn runs this, in uvicorn main:app, the app refers to this gives ame to store


# every request passes through this
# if we run on 5500 port and frontend tries for 8000/products, thats different port and hence wont allow any request
#CORSMiddleware tels browser , api request allowed from other origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  #   '*' allow requests from literally any origin, for real world replace '*' with actual domain
    allow_credentials=True, # req for cookie based but standard to write but we just JWT so its alright
    # used for sending auth lik EG??????

    allow_methods=["*"], # all HTTP method from other origins
    allow_headers=["*"], # custome header allowed, since we need Authorization: Bearer <token> header
)

# CORS is security feature blocking frontend from calling APIon different originunless API alows it
# ince my frontend on HTML will chek tomorow and backend 8000 run on different ports locally, I added CORS


#response_model- tells what we send back to frontend
# if UserOut has only id,email,role AND DB user has id,email,password,role
# response model based on UserOut will not give password makes it safe
@app.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    # payload-input from frontend,pydantic validates it
    existing = db.query(User).filter(User.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(email=payload.email, hashed_password=hash_password(payload.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user




# FastAPI would give every attribute for a person-id,email,password and what not
#response model restricts to certain attributes to be shared

# @app.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
# def register(user: UserCreate, db: Depends(get_db)):
#     exisitng= db.query(User.email==user.email).first()
#
#     if exisitng:
#         raise HTTPException(status_code=400,detail="Email already registered")
#
#     x = User(email=user.email, hashed_pass=hash_password(user.password))
#     db.add(x)
#     db.commit()
#     db.refresh() # ?????
#     return x


# @app.post("/login",response_model=Token) #??why token





# every login is
@app.post("/login", response_model=Token)
def login(payload: LoginRequest, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.email == payload.email).first()

    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Incorrect email or password")

    token = access_token(data={"sub": user.email, "role": user.role.value})
    return {"access_token": token, "token_type": "bearer"}



@app.get("/products", response_model=list[ProductOut])
def list_products(
    category: Optional[str] = None,
    brand: Optional[str] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db),
):
    query = db.query(Product)

    if category:
        query = query.filter(Product.category == category)
    if brand:
        query = query.filter(Product.brand == brand)
    if search:
        query = query.filter(Product.name.ilike(f"%{search}%"))

    return query.all()



# admin only
@app.post("/products", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def create_product(
    payload: ProductCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    product = Product(**payload.dict())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


@app.get("/me", response_model=UserOut)
def read_me(current_user: User = Depends(get_curr_user)):
    return current_user

# this is for returning what aprticular details are of user
# id,email,role
# USE case- frontend would refer to this instead of asking USER to log in again
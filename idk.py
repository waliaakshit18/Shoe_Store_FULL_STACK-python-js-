# %dialect://username:password@host:port/database_name
#enginer
from sqlalchemy import create_engine  # create_engine SQLAlchemy's connection to database.
from sqlalchemy.orm import sessionmaker,declarative_base

SQLALCHEMY_DB_URL= "sqlite:///./shoestore.db"
                    # dialect://username:password@host:port/database_name
                    # for postgres its: postgresql://myuser:mypass@localhost:5432/shoestore_db

engine= create_engine(
    SQLALCHEMY_DB_URL,
    connect_args={"check_same_thread":False}
)
# By default sql_Lite assumes single thread
# for multiple threads SQL_LITE crashes as FASTAPI can handle parllel threads, thats why said false
# Postgres,mysql doesnt have this restriction

# used sqlLite because no SERVER setup/Configuration just wrapped in a file for less time to test out project


Session_Local= sessionmaker(autocommit=False, autoflush=False, bind=engine)
# session- workspace to interact with DB(like crud operation)
# not autosaving until .commit() called
# "Flush" means SQLAlchemy sends your pending changes to the DB without saving like draft


Base=declarative_base()
# To ineract with db withour sql queries we have this from SQL-ALchemy
# kind of a bridge between python and sql tables
# SQLAlchemy maps Python classes to tables via declarative_base


def get_db():
    db = Session_Local()   # 1. open a new DB session
    try:
        yield db          # 2. hand that session to whichever route asked for it
    finally:
        db.close()         # 3. after the route is done (success or error), close it


# whenver Traffic increases, DB becomes bottleneck, we need indexes, for faster query search
# Use connection pooling, like every request should not create new connection to DB, reuse same connection
# adding load balancer and cache operation which are expensive db operation

# caching- instead querying same hting iver and over we sotre that value in REDIS

# http://127.0.0.1:8000


# eg
# LOGIN
# user.email = a@gmail.com
#         ↓
# JWT
# sub = a@gmail.com
#         ↓
# REQUEST
# Bearer token
#         ↓
# decode JWT
#         ↓
# payload["sub"]
#         ↓
# a@gmail.com
#         ↓
# find User in DB
#         ↓
# "This request belongs to a@gmail.com"


# ARCHITECTURE OF PROJECT:
#
# REGISTER
#    ↓
# Create User
#
# LOGIN
#    ↓
# Verify password
#    ↓
# Issue JWT
#
# EVERY PROTECTED REQUEST
#    ↓
# JWT
#    ↓
# get_curr_user()
#    ↓
# Identify user
#
# ADMIN REQUEST
#    ↓
# require_admin()
#    ↓
# Check database role
#    ↓
# Allow / Reject



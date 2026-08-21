# there should be no easy way to make admin we have to set it ourslevs

from idk import Session_Local


from model import User

db = Session_Local()
user = db.query(User).filter(User.email == "b@gmail.com").first()

if user:
    user.role = "admin"
    db.commit()

    print(f"{user.email} is now admin")
else:
    print("User not found")

db.close()
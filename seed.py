from models import User, Item, Freebie, session

# Clear old data
session.query(Freebie).delete()
session.query(User).delete()
session.query(Item).delete()

# Users
u1 = User(name="Amos")
u2 = User(name="Mary")

# Items
i1 = Item(name="Water Bottle")
i2 = Item(name="T-Shirt")
i3 = Item(name="Cap")

# Freebies
f1 = Freebie(user=u1, item=i1)
f2 = Freebie(user=u1, item=i2)
f3 = Freebie(user=u2, item=i3)

session.add_all([u1, u2, i1, i2, i3, f1, f2, f3])
session.commit()

print("Database seeded successfully!")

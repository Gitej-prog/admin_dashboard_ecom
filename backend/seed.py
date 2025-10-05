from app import mongo
from datetime import datetime, timedelta
if __name__ == '__main__':
    mongo.db.products.delete_many({})
    mongo.db.orders.delete_many({})
    mongo.db.users.delete_many({})
    mongo.db.users.insert_one({'username':'admin','password':'adminpass','role':'admin'})
    # sample products
    products = [
        {'name':'Sneakers A','price':59.99,'stock':50,'category':'Shoes','images':[],'created_at':datetime.utcnow()},
        {'name':'T-Shirt B','price':19.99,'stock':200,'category':'Clothing','images':[],'created_at':datetime.utcnow()}
    ]
    mongo.db.products.insert_many(products)
    # sample orders with totals for analytics
    now = datetime.utcnow()
    orders = []
    for i in range(10):
        orders.append({'items':[], 'total': (i+1)*10, 'created_at': now - timedelta(days=i)})
    mongo.db.orders.insert_many(orders)
    print('seeded')

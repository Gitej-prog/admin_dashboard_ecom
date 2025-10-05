from flask import Flask, jsonify, request
from flask_pymongo import PyMongo
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from datetime import datetime, timedelta
from bson.objectid import ObjectId
import os

app = Flask(__name__)
app.config['MONGO_URI'] = os.getenv('MONGO_URI', 'mongodb://mongo:27017/ecommerce_dashboard')
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET', 'replace_with_real_secret')

mongo = PyMongo(app)
jwt = JWTManager(app)

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status':'ok','time': datetime.utcnow().isoformat()})

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')
    # Simple demo auth: check users collection
    user = mongo.db.users.find_one({'username': username})
    if not user or user.get('password') != password:
        return jsonify({'msg':'bad username or password'}), 401
    token = create_access_token(identity={'id': str(user.get('_id')), 'username': username, 'role': user.get('role','admin')}, expires_delta=timedelta(hours=8))
    return jsonify({'access_token': token, 'user': {'username': username, 'role': user.get('role','admin')}})

@app.route('/api/products', methods=['GET','POST'])
@jwt_required(optional=True)
def products():
    if request.method == 'GET':
        docs = list(mongo.db.products.find().sort('created_at', -1))
        out = []
        for d in docs:
            d['id'] = str(d['_id'])
            d.pop('_id', None)
            out.append(d)
        return jsonify(out)
    else:
        data = request.get_json() or {}
        data['created_at'] = datetime.utcnow()
        res = mongo.db.products.insert_one(data)
        return jsonify({'id': str(res.inserted_id)}), 201

@app.route('/api/orders', methods=['GET','POST'])
@jwt_required(optional=True)
def orders():
    if request.method == 'GET':
        docs = list(mongo.db.orders.find().sort('created_at', -1))
        out = []
        for d in docs:
            d['id'] = str(d['_id'])
            d.pop('_id', None)
            out.append(d)
        return jsonify(out)
    else:
        data = request.get_json() or {}
        data['created_at'] = datetime.utcnow()
        res = mongo.db.orders.insert_one(data)
        return jsonify({'id': str(res.inserted_id)}), 201

@app.route('/api/analytics/sales-by-day', methods=['GET'])
def sales_by_day():
    days = int(request.args.get('days', 30))
    start = datetime.utcnow() - timedelta(days=days)
    pipeline = [
        {'$match': {'created_at': {'$gte': start}}},
        {'$group': {'_id': {'$dateToString': {'format':'%Y-%m-%d','date':'$created_at'}}, 'total': {'$sum': '$total'}, 'count': {'$sum': 1}}},
        {'$sort': {'_id': 1}}
    ]
    res = list(mongo.db.orders.aggregate(pipeline))
    dates = [r['_id'] for r in res]
    totals = [r.get('total',0) for r in res]
    return jsonify({'dates': dates, 'totals': totals})

if __name__ == '__main__':
    # If running directly, create a default admin user if none
    try:
        mongo.db.users.insert_one({'username':'admin','password':'adminpass','role':'admin'})
    except Exception:
        pass
    app.run(host='0.0.0.0', port=5000)

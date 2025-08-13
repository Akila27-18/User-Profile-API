from flask import Flask, request
from flask_restful import Resource, Api

app = Flask(__name__)
api = Api(app)

# Fake in-memory database
users = {}
next_id = 1

class UserList(Resource):
    def get(self):
        return list(users.values()), 200

    def post(self):
        global next_id
        data = request.get_json()
        if not data or 'name' not in data or 'email' not in data:
            return {"error": "Missing name or email"}, 400
        
        user = {
            "id": next_id,
            "name": data['name'],
            "email": data['email']
        }
        users[next_id] = user
        next_id += 1
        return user, 201


class User(Resource):
    def get(self, user_id):
        if user_id not in users:
            return {"error": "User not found"}, 404
        return users[user_id], 200

    def put(self, user_id):
        if user_id not in users:
            return {"error": "User not found"}, 404
        
        data = request.get_json()
        if not data:
            return {"error": "No data provided"}, 400
        
        user = users[user_id]
        user['name'] = data.get('name', user['name'])
        user['email'] = data.get('email', user['email'])
        return user, 200

    def delete(self, user_id):
        if user_id not in users:
            return {"error": "User not found"}, 404
        deleted = users.pop(user_id)
        return deleted, 200


# Routes
api.add_resource(UserList, '/users')        # GET, POST
api.add_resource(User, '/users/<int:user_id>')  # GET, PUT, DELETE

if __name__ == '__main__':
    app.run(debug=True)

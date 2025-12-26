from flask import Blueprint, request, jsonify
import requests
from app.utils.jwt_helpers import generate_token
from app.models.models import UserProgress

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    # Try Fake Store API login first
    if 'email' in data:
        data['username'] = data['email'].split('@')[0]
        user_email = data['email']
        del data['email']
    else:
        user_email = data.get('username', '')
    response = requests.post("https://fakestoreapi.com/auth/login", json=data)
    if response.status_code == 200:
        user_data = response.json()
        user_data['email'] = user_email
        user_data['name'] = user_email.split('@')[0] if '@' in user_email else user_email
        token = generate_token(user_data)
        return jsonify({
            'user': user_data,
            'token': token
        })
    # If Fake Store API fails, try local login for users in UserProgress
    user = UserProgress.query.filter_by(email=user_email).first()
    if user:
        user_data = {
            'email': user.email,
            'name': user.email.split('@')[0],
            'local': True
        }
        token = generate_token(user_data)
        return jsonify({
            'user': user_data,
            'token': token
        })
    else:
        return jsonify({'message': 'Invalid credentials'}), 401

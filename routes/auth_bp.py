from flask import Blueprint, request, jsonify
from straw import db 
from models.user import User
from schemas.user import UserCreate, UserLogin , UserResponse
from werkzeug.security import check_password_hash, generate_password_hash
from flask_jwt_extended import create_access_token, jwt_required,get_jwt_identity
from pydantic import ValidationError

from datetime import timedelta
auth_bp=Blueprint('auth_bp', __name__)

@auth_bp.route('/api/sign_up', methods=['POST'])
def sign_up():
    try:
        data=UserCreate(**request.json)
    except ValidationError as e:
        return jsonify({'error':str(e)}), 400
    
    if User.query.filter((User.email==data.email)| (User.username==data.username)).first():
        return jsonify({'error': 'user already exists'}), 400
    
    new_user=User(username=data.username, email=data.email, role='customer')
    new_user.set_password(data.password)

    db.session.add(new_user)
    db.session.commit()

    return jsonify(UserResponse.model_validate(new_user).dict()), 201

@auth_bp.route('/api/login', methods=['POST'])
def login ():
    try:
        data=UserLogin(**request.json)
    except ValidationError as e:
        return jsonify({'error':str(e)}), 400
    
    user=User.query.filter_by(email=data.email).first()
    if not user or not user.check_password(data.password):
        return jsonify({'error':'invalid email or password'}), 401
   
#to generate JWT with role
    access_token=create_access_token(
        identity={'id': user.id,'role':user.role},
        expires_delta=timedelta(hours=1)
    )
    return jsonify({
        'access_token': access_token,
        'token_type': 'Bearer',
        'user': {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'role': user.role,
            'is_active': user.Is_active
        }
    }), 200

        

    

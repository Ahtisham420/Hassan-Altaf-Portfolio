from flask import Blueprint, request, jsonify
from app.models.models import UserProgress
from app import db
from app.utils.jwt_helpers import token_required

progress_bp = Blueprint('progress', __name__)

@progress_bp.route('/progress/<email>', methods=['GET'])
@token_required
def get_progress(email):
    # Ensure user can only access their own data
    if request.user_data.get('email') != email:
        return jsonify({'message': 'Unauthorized access'}), 403
    
    courses = UserProgress.query.filter_by(email=email).all()
    return jsonify([
        {"course": c.course, "progress": c.progress}
        for c in courses
    ])

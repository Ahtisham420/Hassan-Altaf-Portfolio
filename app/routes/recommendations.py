from flask import Blueprint, request, jsonify
from app.models.models import UserProgress
from app.services.gutendex import get_books_by_keyword
from app.utils.jwt_helpers import token_required

recommend_bp = Blueprint('recommend', __name__)

@recommend_bp.route('/recommendations/<email>', methods=['GET'])
@token_required
def recommend_books(email):
    progress = UserProgress.query.filter_by(email=email).all()
    if not progress:
        return jsonify([])
    books = []
    for p in progress:
        books += get_books_by_keyword(p.course)
    # Remove duplicates by title
    seen = set()
    unique_books = []
    for b in books:
        if b['title'] not in seen:
            unique_books.append(b)
            seen.add(b['title'])
    return jsonify(unique_books[:5])  # Limit to 5 recommendations

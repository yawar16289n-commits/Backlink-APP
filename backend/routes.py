from flask import Blueprint, request, jsonify
from database import db
from models import Backlink

bp = Blueprint('api', __name__, url_prefix='/api')

# ➕ Create backlink
@bp.route('/backlinks', methods=['POST'])
def create_backlink():
    data = request.get_json()

    new_backlink = Backlink(
        project_name=data.get('projectName'),
        website=data.get('website'),
        url=data.get('url'),
        domain_authority=data.get('domainAuthority'),
        spam_score=data.get('spamScore')
    )
    db.session.add(new_backlink)
    db.session.commit()

    return jsonify({"message": "Backlink added successfully", "backlink": new_backlink.to_dict()}), 201


# 📋 Get all backlinks
@bp.route('/backlinks', methods=['GET'])
def get_backlinks():
    backlinks = Backlink.query.order_by(Backlink.id.desc()).all()
    return jsonify([b.to_dict() for b in backlinks]), 200


# ✏️ Update backlink
@bp.route('/backlinks/<int:id>', methods=['PUT'])
def update_backlink(id):
    backlink = Backlink.query.get_or_404(id)
    data = request.get_json()

    backlink.project_name = data.get('projectName', backlink.project_name)
    backlink.website = data.get('website', backlink.website)
    backlink.url = data.get('url', backlink.url)
    backlink.domain_authority = data.get('domainAuthority', backlink.domain_authority)
    backlink.spam_score = data.get('spamScore', backlink.spam_score)

    db.session.commit()
    return jsonify({"message": "Backlink updated successfully", "backlink": backlink.to_dict()}), 200


# ❌ Delete backlink
@bp.route('/backlinks/<int:id>', methods=['DELETE'])
def delete_backlink(id):
    backlink = Backlink.query.get_or_404(id)
    db.session.delete(backlink)
    db.session.commit()
    return jsonify({"message": "Backlink deleted successfully"}), 200

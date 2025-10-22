from flask import Blueprint, request, jsonify
from database import db
from models import Backlink
import pandas as pd
import io

bp = Blueprint('api', __name__, url_prefix='/api')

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

@bp.route('/backlinks', methods=['GET'])
def get_backlinks():
    backlinks = Backlink.query.order_by(Backlink.id.desc()).all()
    return jsonify([b.to_dict() for b in backlinks]), 200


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
    return jsonify({"message": "Backlink updated successfully", 
                    "backlink": backlink.to_dict()
    }), 200


@bp.route('/backlinks/<int:id>', methods=['DELETE'])
def delete_backlink(id):
    backlink = Backlink.query.get_or_404(id)
    db.session.delete(backlink)
    db.session.commit()
    return jsonify({"message": "Backlink deleted successfully"}), 200


@bp.route('/backlinks/upload', methods=['POST'])
def upload_backlinks():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    try:
        # Detect if it's CSV or Excel
        if file.filename.endswith('.csv'):
            df = pd.read_csv(file)
        elif file.filename.endswith(('.xls', '.xlsx')):
            df = pd.read_excel(file)
        else:
            return jsonify({'error': 'Unsupported file format. Use CSV or Excel.'}), 400

        # Normalize column names to match model
        df.columns = [c.strip().lower() for c in df.columns]

        count = 0
        for _, row in df.iterrows():
            backlink = Backlink(
                project_name=row.get('projectname') or row.get('project_name'),
                website=row.get('website'),
                url=row.get('url'),
                domain_authority=row.get('domainauthority') or row.get('domain_authority'),
                spam_score=row.get('spamscore') or row.get('spam_score')
            )
            db.session.add(backlink)
            count += 1

        db.session.commit()
        return jsonify({'message': f'{count} backlinks inserted successfully'}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

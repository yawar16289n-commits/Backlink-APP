from datetime import datetime
from database import db

class Backlink(db.Model):
    __tablename__ = 'backlinks'

    id = db.Column(db.Integer, primary_key=True)
    project_name = db.Column(db.String(255), nullable=True)
    website = db.Column(db.String(255), nullable=False)
    url = db.Column(db.String(2048), nullable=False)
    domain_authority = db.Column(db.Integer, nullable=True)
    spam_score = db.Column(db.Integer, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "projectName": self.project_name,
            "website": self.website,
            "url": self.url,
            "domainAuthority": self.domain_authority,
            "spamScore": self.spam_score,
            "createdAt": self.created_at.isoformat() if self.created_at else None,
            "updatedAt": self.updated_at.isoformat() if self.updated_at else None,
        }

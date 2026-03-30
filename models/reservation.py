from datetime import datetime
from models import db
from sqlalchemy import Column, String
class Reservation(db.Model):
    __tablename__ = 'reservations'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    spot_id = db.Column(db.Integer, db.ForeignKey('parking_spots.id'))
    
    start_time = db.Column(db.DateTime, default=datetime.utcnow)
    end_time = db.Column(db.DateTime, nullable=True)  # ✅ replaces `leaving_timestamp`
    cost = db.Column(db.Float)
    vehicle_number = Column(String(20), nullable=False) 
    user = db.relationship('User', backref='reservations')
    spot = db.relationship('ParkingSpot', backref='reservations')

from sqlalchemy import Column, Integer, String, Float
from models import db
from sqlalchemy.orm import relationship

class ParkingLot(db.Model):
    __tablename__ = 'parking_lots'

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    address = Column(String(200), nullable=False)
    pin_code = Column(String(10), nullable=False)
    price_per_hour = Column(Float, nullable=False)
    max_spots = Column(Integer, nullable=False)

    # Don't store these in the DB
    spots = relationship('ParkingSpot', backref='lot', cascade="all, delete-orphan")

    @property
    def available_spots(self):
        return len([spot for spot in self.spots if spot.status == 'A'])

    @property
    def occupied_spots(self):
        return len([spot for spot in self.spots if spot.status == 'O'])

from flask import Blueprint, render_template, redirect, request, url_for, flash
from flask_login import login_required, current_user
from datetime import datetime
from models import db
from models.parking_lot import ParkingLot
from models.parking_spot import ParkingSpot
from models.reservation import Reservation

user_bp = Blueprint('user', __name__, url_prefix='/user')


@user_bp.route('/main')
@login_required
def main():
    reservations = Reservation.query.filter_by(user_id=current_user.id).order_by(Reservation.start_time.desc()).all()
    return render_template('user/main.html', reservations=reservations, user=current_user)


@user_bp.route('/booking', methods=['GET', 'POST'])
@login_required
def book():
    if request.method == 'POST':
        lot_id = request.form['lot_id']
        vehicle_number = request.form.get('vehicle_number')

        if not vehicle_number:
            flash('Vehicle number is required.', 'danger')
            return redirect(url_for('user.book'))

        available_spot = ParkingSpot.query.filter_by(lot_id=lot_id, status='A').first()
        if not available_spot:
            flash("No available spots in this lot.", "danger")
            return redirect(url_for('user.book'))

          # Check if this vehicle already has an active reservation
        existing =Reservation.query.filter_by(vehicle_number=vehicle_number,end_time=None).first()
        if existing:
            flash("This vehicle is already parked and not yet checked out.", "warning")
            return redirect(url_for('user.book'))

        available_spot.status = 'O'
        reservation = Reservation(
            user_id=current_user.id,
            spot_id=available_spot.id,
            start_time=datetime.now(),
            vehicle_number=vehicle_number
        )
        db.session.add(reservation)
        db.session.commit()

        flash(f"Spot {available_spot.id} booked successfully.", "success")
        return redirect(url_for('user.main'))

    lots = ParkingLot.query.all()
    return render_template('user/booking.html', lots=lots, user=current_user)


@user_bp.route('/release/<int:reservation_id>', methods=['POST'])
@login_required
def release(reservation_id):
    reservation = Reservation.query.get_or_404(reservation_id)
    if reservation.user_id != current_user.id:
        flash("Unauthorized operation.", "danger")
        return redirect(url_for('user.main'))

    if reservation.end_time is not None:
        flash("This reservation has already been completed.", "info")
        return redirect(url_for('user.main'))

    reservation.end_time = datetime.now()
    reservation.spot.status = 'A'

    duration = (reservation.end_time - reservation.start_time).total_seconds() / 3600
    cost = round(duration * reservation.spot.lot.price_per_hour, 2)
    reservation.cost = cost

    db.session.commit()
    flash(f"Spot released. Total cost: ₹{cost}", "success")
    return redirect(url_for('user.main'))

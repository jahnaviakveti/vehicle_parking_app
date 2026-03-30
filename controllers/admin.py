from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import db
from models.parking_lot import ParkingLot
from models.parking_spot import ParkingSpot
from models.reservation import Reservation
from models.user import User

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# Admin Access Decorator
def admin_required(view_func):
    from functools import wraps
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            flash('Admin access required.', 'danger')
            return redirect(url_for('auth.login'))
        return view_func(*args, **kwargs)
    return wrapper

# Admin Dashboard
@admin_bp.route('/dashboard')
@admin_required
def dashboard():
    lots = ParkingLot.query.all()
    users = User.query.all()

    chart_labels = [lot.name for lot in lots]
    available_data = [lot.available_spots for lot in lots]
    occupied_data = [lot.occupied_spots for lot in lots]

    return render_template(
        'admin/dashboard.html',
        lots=lots,
        users=users,
        chart_labels=chart_labels,
        available_data=available_data,
        occupied_data=occupied_data
    )

# Add Parking Lot
@admin_bp.route('/lot/add', methods=['GET', 'POST'])
@admin_required
def add_parking_lot():
    if request.method == 'POST':
        name = request.form['name']
        address = request.form['address']
        pin_code = request.form['pin_code']
        price_per_hour = float(request.form['price_per_hour'])
        max_spots = int(request.form['max_spots'])

        new_lot = ParkingLot(
            name=name,
            address=address,
            pin_code=pin_code,
            price_per_hour=price_per_hour,
            max_spots=max_spots
        )
        db.session.add(new_lot)
        db.session.commit()

        # Create empty spots as per max_spots
        for _ in range(max_spots):
            spot = ParkingSpot(lot_id=new_lot.id, status='A')
            db.session.add(spot)

        db.session.commit()
        flash('Parking lot and spots added successfully!', 'success')
        return redirect(url_for('admin.dashboard'))

    return render_template('admin/add_lot.html')


# Edit Parking Lot
@admin_bp.route('/lot/edit/<int:lot_id>', methods=['GET', 'POST'])
@admin_required
def edit_parking_lot(lot_id):
    lot = ParkingLot.query.get_or_404(lot_id)

    if request.method == 'POST':
        old_max = lot.max_spots
        lot.address = request.form['address']
        lot.pin_code = request.form['pin_code']
        lot.price_per_hour = float(request.form['price_per_hour'])
        new_max = int(request.form['max_spots'])

        if new_max != old_max:
            difference = new_max - old_max
            if difference > 0:
                # Add new spots (status = Available)
                for _ in range(difference):
                    new_spot = ParkingSpot(lot_id=lot.id, status='A')
                    db.session.add(new_spot)
            elif difference < 0:
                # Remove unoccupied spots only
                removable = [spot for spot in lot.spots if spot.status == 'A'][:abs(difference)]
                if len(removable) < abs(difference):
                    flash('Cannot reduce max spots: Not enough available spots to remove.', 'danger')
                    return redirect(url_for('admin.edit_parking_lot', lot_id=lot_id))
                for spot in removable:
                    db.session.delete(spot)

            lot.max_spots = new_max

        db.session.commit()
        flash('Parking Lot updated successfully.', 'success')
        return redirect(url_for('admin.dashboard'))

    return render_template('admin/edit_lot.html', lot=lot)


# Delete Parking Lot
@admin_bp.route('/lot/delete/<int:lot_id>', methods=['POST'])
@admin_required
def delete_parking_lot(lot_id):
    lot = ParkingLot.query.get_or_404(lot_id)

    # Check if all spots are available
    occupied_spots = ParkingSpot.query.filter_by(lot_id=lot.id, status='O').count()
    if occupied_spots > 0:
        flash("❌ Cannot delete this lot. Some spots are still occupied.", "danger")
        return redirect(url_for('admin.dashboard'))

    # Delete all related spots first (if required by cascade settings)
    ParkingSpot.query.filter_by(lot_id=lot.id).delete()
    db.session.delete(lot)
    db.session.commit()
    flash("✅ Parking lot deleted successfully.", "success")
    return redirect(url_for('admin.dashboard'))


# View Parking Spots
@admin_bp.route('/lot/<int:lot_id>/spots')
@admin_required
def view_parking_spots(lot_id):
    lot = ParkingLot.query.get_or_404(lot_id)
    spots = ParkingSpot.query.filter_by(lot_id=lot.id).all()
    return render_template('admin/parking_spots.html', lot=lot, spots=spots)


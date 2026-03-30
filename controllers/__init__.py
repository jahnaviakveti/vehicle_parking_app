from .auth import auth_bp
from .admin import admin_bp
from .user import user_bp

# This file is used to import and organize all controller blueprints.
# These blueprints should be registered in your main app (__init__.py or app.py)
# like so:
# 
#     from controllers import auth_bp, admin_bp, user_bp
#     app.register_blueprint(auth_bp)
#     app.register_blueprint(admin_bp)
#     app.register_blueprint(user_bp)

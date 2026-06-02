from flask import Blueprint
from middleware.auth_middleware import admin_required
from controllers.admin_controller import get_dashboard_stats, create_product, update_product, delete_product, update_order_status

admin_routes = Blueprint("admin_routes", __name__)

@admin_routes.route("/dashboard", methods=["GET"])
@admin_required
def dashboard():
    return get_dashboard_stats()

@admin_routes.route("/products", methods=["POST"])
@admin_required
def add_product():
    return create_product()

@admin_routes.route("/products/<int:product_id>", methods=["PUT"])
@admin_required
def edit_product(product_id):
    return update_product(product_id)

@admin_routes.route("/products/<int:product_id>", methods=["DELETE"])
@admin_required
def remove_product(product_id):
    return delete_product(product_id)
    
@admin_routes.route("/orders/<int:order_id>/status", methods=["PUT"])
@admin_required
def change_order_status(order_id):
    return update_order_status(order_id)
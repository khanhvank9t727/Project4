from database.db import db
from models.products_model import G4Product
from models.order_model import G4Order
from models.user_model import G4User
from utils.response import success_response, error_response
from flask import request

def get_dashboard_stats():
    total_orders = G4Order.query.count()
    total_revenue = db.session.query(db.func.sum(G4Order.HKKM_Total_Amount)).filter(G4Order.HKKM_Status != 'Cancelled').scalar() or 0
    total_users = G4User.query.filter_by(HKKM_Role="Customer").count()
    
    return success_response("Stats fetched successfully", {
        "total_orders": total_orders,
        "total_revenue": total_revenue,
        "total_users": total_users
    })

def create_product():
    data = request.get_json()
    if not data:
        return error_response("Invalid data", 400)
        
    try:
        new_product = G4Product(
            HKKM_Name=data.get("name"),
            HKKM_Description=data.get("description"),
            HKKM_Base_Price=float(data.get("price", 0)),
            HKKM_Stock_Quantity=int(data.get("stock", 0)),
            HKKM_Category_Id=data.get("category_id"),
            HKKM_Brand_Id=data.get("brand_id"),
            HKKM_Gender=data.get("gender"),
            HKKM_Age_Range=data.get("age_range")
        )
        db.session.add(new_product)
        db.session.commit()
        return success_response("Product created successfully", {"id": new_product.HKKM_Id}, 201)
    except Exception as e:
        return error_response(f"Error creating product: {str(e)}", 500)

def update_product(product_id):
    product = G4Product.query.get(product_id)
    if not product:
        return error_response("Product not found", 404)
        
    data = request.get_json()
    if not data:
        return error_response("Invalid data", 400)
        
    product.HKKM_Name = data.get("name", product.HKKM_Name)
    product.HKKM_Description = data.get("description", product.HKKM_Description)
    product.HKKM_Base_Price = float(data.get("price", product.HKKM_Base_Price))
    product.HKKM_Stock_Quantity = int(data.get("stock", product.HKKM_Stock_Quantity))
    
    db.session.commit()
    return success_response("Product updated successfully")

def delete_product(product_id):
    product = G4Product.query.get(product_id)
    if not product:
        return error_response("Product not found", 404)
        
    db.session.delete(product)
    db.session.commit()
    return success_response("Product deleted successfully")
    
def update_order_status(order_id):
    order = G4Order.query.get(order_id)
    if not order:
        return error_response("Order not found", 404)
        
    data = request.get_json()
    new_status = data.get("status")
    if not new_status:
        return error_response("Missing status", 400)
        
    order.HKKM_Status = new_status
    db.session.commit()
    return success_response("Order status updated successfully")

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
<<<<<<< HEAD
    total_products = G4Product.query.count()
=======
>>>>>>> a91f10cd2955a4a22263189119fb2b4014d3e6ff
    
    return success_response("Stats fetched successfully", {
        "total_orders": total_orders,
        "total_revenue": total_revenue,
<<<<<<< HEAD
        "total_users": total_users,
        "total_products": total_products
=======
        "total_users": total_users
>>>>>>> a91f10cd2955a4a22263189119fb2b4014d3e6ff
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
<<<<<<< HEAD

def get_all_orders():
    orders = G4Order.query.order_by(G4Order.HKKM_Created_At.desc()).all()
    order_list = []
    for order in orders:
        products_names = []
        for item in order.items:
            if item.product:
                products_names.append(f"{item.product.HKKM_Name} (x{item.HKKM_Quantity})")
            
        user = G4User.query.get(order.HKKM_User_Id)
        order_list.append({
            "id": order.HKKM_Id,
            "code": f"#G4-{1000 + order.HKKM_Id}",
            "customer": user.HKKM_Full_Name if user else "Khách Vãng Lai",
            "phone": user.HKKM_Phone if user and user.HKKM_Phone else "Không có",
            "total": order.HKKM_Total_Amount,
            "status": order.HKKM_Status,
            "date": order.HKKM_Created_At.strftime("%d/%m/%Y") if order.HKKM_Created_At else "",
            "products": products_names
        })
    return success_response("Orders fetched successfully", order_list)

def get_all_users():
    users = G4User.query.order_by(G4User.HKKM_Id.desc()).all()
    user_list = []
    for user in users:
        user_list.append({
            "id": f"#U{user.HKKM_Id:03d}",
            "raw_id": user.HKKM_Id,
            "name": user.HKKM_Full_Name,
            "email": user.HKKM_Email,
            "role": user.HKKM_Role,
            "date": user.HKKM_Created_At.strftime("%d/%m/%Y") if user.HKKM_Created_At else ""
        })
    return success_response("Users fetched successfully", user_list)

def lock_user(user_id):
    user = G4User.query.get(user_id)
    if not user:
        return error_response("User not found", 404)
    if user.HKKM_Role == 'ADMIN':
        return error_response("Cannot lock an admin", 400)
        
    user.HKKM_Role = "LOCKED"
    db.session.commit()
    return success_response("User locked successfully")
=======
>>>>>>> a91f10cd2955a4a22263189119fb2b4014d3e6ff

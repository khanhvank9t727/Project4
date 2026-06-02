from flask import Blueprint
from controllers.categories_controller import get_categories

category_routes = Blueprint("category_routes", __name__)

<<<<<<< HEAD
@category_routes.route("/", methods=["GET"], strict_slashes=False)
=======
@category_routes.route("/", methods=["GET"])
>>>>>>> a91f10cd2955a4a22263189119fb2b4014d3e6ff
def fetch_categories():
    return get_categories()

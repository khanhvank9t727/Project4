from models.category_model import G4Category
from utils.response import success_response, error_response

def get_categories():
    categories = G4Category.query.all()
    cat_list = []
    for cat in categories:
        cat_list.append({
            "id": cat.HKKM_Id,
<<<<<<< HEAD
            "name": cat.HKKM_Name
=======
            "name": cat.HKKM_Name,
            "description": cat.HKKM_Description
>>>>>>> a91f10cd2955a4a22263189119fb2b4014d3e6ff
        })
    return success_response("Categories fetched successfully", cat_list)

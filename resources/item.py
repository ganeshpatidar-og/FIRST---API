from flask import request
import uuid
from db.item import ItemDatabase
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from schemas import SuccessMessageSchema ,ItemOptionalQuerySchema,ItemQuerySchema, ItemGetSchema, ItemSchema
from flask_jwt_extended import jwt_required


blp = Blueprint("items",__name__,description="operation on items")


@blp.route("/items")
class Item(MethodView):

    def __init__(self):
        self.db = ItemDatabase()
    @jwt_required()
    @blp.response(200 , ItemGetSchema(many=True))
    @blp.arguments(ItemOptionalQuerySchema ,location="query")
    def get(self,args):
    
        id = args.get('id')
    
        if id is None:
            return self.db.get_items()
        
        else:
            result = self.db.get_item(id)
            if result is None:
                 abort(404, message="record doesn't exist")
            return result
    
    @jwt_required()
    @blp.arguments(ItemSchema)
    @blp.response(200, SuccessMessageSchema)
    @blp.arguments(ItemOptionalQuerySchema ,location="query")
    def put(self,request_data , args):
        id = args.get('id')
        if self.db.update_item(id,request_data):
             return {'message':'Item updated successfully'}
        abort(404,message="Item not found")

    @jwt_required()
    @blp.arguments(ItemSchema)
    @blp.response(200,SuccessMessageSchema)
    def post(self,request_data):
        id = uuid.uuid4().hex
        self.db.add_item(id,request_data)
        return {'message':"Item added successfully"},201
    

    @jwt_required()
    @blp.response(200, SuccessMessageSchema)
    @blp.arguments(ItemOptionalQuerySchema ,location="query")
    def delete(self,args):
        id = args.get('id')
        if self.db.delete_item(id):
            return {'message': "Item deleted successfully"}
        abort(404, message="Given id doesn't exits")

        
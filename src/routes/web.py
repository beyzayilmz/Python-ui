from flask import Blueprint, request, jsonify
from ..services.diet_service import DietService

web_bp = Blueprint('web', __name__)

@web_bp.route('/api/diet', methods=['POST'])
def create_diet():
    data = request.json
    diet_service = DietService()
    result = diet_service.create_diet(data)
    return jsonify(result), 201

@web_bp.route('/api/diet/<user_id>', methods=['GET'])
def get_diet(user_id):
    diet_service = DietService()
    result = diet_service.get_diet(user_id)
    return jsonify(result), 200

@web_bp.route('/api/diet/<user_id>', methods=['PUT'])
def update_diet(user_id):
    data = request.json
    diet_service = DietService()
    result = diet_service.update_diet(user_id, data)
    return jsonify(result), 200

@web_bp.route('/api/diet/<user_id>', methods=['DELETE'])
def delete_diet(user_id):
    diet_service = DietService()
    result = diet_service.delete_diet(user_id)
    return jsonify(result), 204
from flask import Flask, jsonify, request
from tasks import tasks

app = Flask(__name__)

#GET route
@app.route('/tasks',methods = ['GET'])
def get_data():
    return jsonify(tasks)

#POST route
@app.route('/tasks',methods = ['POST'])
def post_data():
    data = request.get_json()
    new_task = {
        "id" : len(tasks)+1,
        "title" : data["title"],
        "done" : False
    }
    tasks.append(new_task)
    return jsonify(tasks),201

#PUT route
@app.route('/tasks/<int:task_id>',methods = ['PUT'])
def update_data(task_id):
    try:
        data = request.get_json()
        if data is None:
            return jsonify({'message': 'Invalid JSON data'}), 400
            
        for task in tasks:
            if task["id"] == task_id:
                if "title" in data:
                    task["title"] = data["title"]
                if "done" in data:
                    task["done"] = data["done"]
                return jsonify(task), 200
        return jsonify({'message': 'Task not found'}), 404
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

#DELETE route
@app.route('/tasks/<int:task_id>', methods = ['DELETE'])
def delete_data(task_id):
    try:
        for i, task in enumerate(tasks):
            if task["id"] == task_id:
                deleted_task = tasks.pop(i)
                return jsonify({
                    'message': 'Task deleted successfully',
                    'deleted_task': deleted_task
                }), 200
        return jsonify({'message': 'Task not found'}), 404
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
from flask import render_template, Blueprint, request, jsonify
from templates.apps.models import db, Task, Comment

app_blueprint = Blueprint('app', __name__)
api_blueprint = Blueprint('api', __name__, url_prefix='/api')

# Frontend routes
@app_blueprint.route('/')
@app_blueprint.route('/app')
def index():
	return render_template("index.html")

# Task CRUD API Endpoints

@api_blueprint.route('/tasks', methods=['GET'])
def get_tasks():
	"""Get all tasks"""
	try:
		tasks = Task.query.all()
		return jsonify({
			'success': True,
			'data': [task.to_dict() for task in tasks]
		}), 200
	except Exception as e:
		return jsonify({'success': False, 'error': str(e)}), 500

@api_blueprint.route('/tasks', methods=['POST'])
def create_task():
	"""Create a new task"""
	try:
		data = request.get_json()
		
		# Validate required fields
		if not data or 'title' not in data:
			return jsonify({
				'success': False,
				'error': 'Title is required'
			}), 400
		
		# Create new task
		task = Task(
			title=data['title'],
			description=data.get('description', '')
		)
		
		db.session.add(task)
		db.session.commit()
		
		return jsonify({
			'success': True,
			'data': task.to_dict()
		}), 201
		
	except Exception as e:
		db.session.rollback()
		return jsonify({'success': False, 'error': str(e)}), 500

@api_blueprint.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
	"""Get a single task by ID"""
	try:
		task = Task.query.get_or_404(task_id)
		return jsonify({
			'success': True,
			'data': task.to_dict()
		}), 200
	except Exception as e:
		return jsonify({'success': False, 'error': str(e)}), 500

@api_blueprint.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
	"""Update an existing task"""
	try:
		task = Task.query.get_or_404(task_id)
		data = request.get_json()
		
		if not data:
			return jsonify({
				'success': False,
				'error': 'No data provided'
			}), 400
		
		# Update fields
		if 'title' in data:
			task.title = data['title']
		if 'description' in data:
			task.description = data['description']
		
		db.session.commit()
		
		return jsonify({
			'success': True,
			'data': task.to_dict()
		}), 200
		
	except Exception as e:
		db.session.rollback()
		return jsonify({'success': False, 'error': str(e)}), 500

@api_blueprint.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
	"""Delete a task (and its comments)"""
	try:
		task = Task.query.get_or_404(task_id)
		
		db.session.delete(task)
		db.session.commit()
		
		return jsonify({
			'success': True,
			'message': 'Task deleted successfully'
		}), 200
		
	except Exception as e:
		db.session.rollback()
		return jsonify({'success': False, 'error': str(e)}), 500

# Comment CRUD API Endpoints

@api_blueprint.route('/tasks/<int:task_id>/comments', methods=['GET'])
def get_comments(task_id):
	"""Get all comments for a task"""
	try:
		# Verify task exists
		task = Task.query.get_or_404(task_id)
		
		comments = Comment.query.filter_by(task_id=task_id).all()
		return jsonify({
			'success': True,
			'data': [comment.to_dict() for comment in comments]
		}), 200
	except Exception as e:
		return jsonify({'success': False, 'error': str(e)}), 500

@api_blueprint.route('/tasks/<int:task_id>/comments', methods=['POST'])
def create_comment(task_id):
	"""Create a new comment for a task"""
	try:
		# Verify task exists
		task = Task.query.get_or_404(task_id)
		
		data = request.get_json()
		
		# Validate required fields
		if not data or 'content' not in data:
			return jsonify({
				'success': False,
				'error': 'Content is required'
			}), 400
		
		# Create new comment
		comment = Comment(
			task_id=task_id,
			content=data['content'],
			author=data.get('author', 'Anonymous')
		)
		
		db.session.add(comment)
		db.session.commit()
		
		return jsonify({
			'success': True,
			'data': comment.to_dict()
		}), 201
		
	except Exception as e:
		db.session.rollback()
		return jsonify({'success': False, 'error': str(e)}), 500

@api_blueprint.route('/comments/<int:comment_id>', methods=['PUT'])
def update_comment(comment_id):
	"""Update an existing comment"""
	try:
		comment = Comment.query.get_or_404(comment_id)
		data = request.get_json()
		
		if not data:
			return jsonify({
				'success': False,
				'error': 'No data provided'
			}), 400
		
		# Update fields
		if 'content' in data:
			comment.content = data['content']
		if 'author' in data:
			comment.author = data['author']
		
		db.session.commit()
		
		return jsonify({
			'success': True,
			'data': comment.to_dict()
		}), 200
		
	except Exception as e:
		db.session.rollback()
		return jsonify({'success': False, 'error': str(e)}), 500

@api_blueprint.route('/comments/<int:comment_id>', methods=['DELETE'])
def delete_comment(comment_id):
	"""Delete a comment"""
	try:
		comment = Comment.query.get_or_404(comment_id)
		
		db.session.delete(comment)
		db.session.commit()
		
		return jsonify({
			'success': True,
			'message': 'Comment deleted successfully'
		}), 200
		
	except Exception as e:
		db.session.rollback()
		return jsonify({'success': False, 'error': str(e)}), 500

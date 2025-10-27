import pytest
from templates import app, init_db
from templates.apps.models import db, Task, Comment

@pytest.fixture
def client():
    """Create a test client for the application"""
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize database
    init_db()
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            yield client
            db.drop_all()

# Task CRUD Tests

def test_get_empty_tasks(client):
    """Test getting all tasks when no tasks exist"""
    response = client.get('/api/tasks')
    assert response.status_code == 200
    data = response.get_json()
    assert data['success'] == True
    assert data['data'] == []

def test_create_task_success(client):
    """Test creating a task successfully"""
    task_data = {
        'title': 'Test Task',
        'description': 'This is a test task'
    }
    response = client.post('/api/tasks', json=task_data)
    
    assert response.status_code == 201
    data = response.get_json()
    assert data['success'] == True
    assert data['data']['title'] == 'Test Task'
    assert data['data']['description'] == 'This is a test task'
    assert 'id' in data['data']
    assert 'created_at' in data['data']

def test_create_task_missing_title(client):
    """Test creating a task without title (should fail)"""
    task_data = {
        'description': 'This is a test task'
    }
    response = client.post('/api/tasks', json=task_data)
    
    assert response.status_code == 400
    data = response.get_json()
    assert data['success'] == False
    assert 'error' in data

def test_get_task_by_id(client):
    """Test getting a specific task by ID"""
    # First create a task
    task_data = {'title': 'Test Task', 'description': 'Test'}
    create_response = client.post('/api/tasks', json=task_data)
    task_id = create_response.get_json()['data']['id']
    
    # Now get the task
    response = client.get(f'/api/tasks/{task_id}')
    
    assert response.status_code == 200
    data = response.get_json()
    assert data['success'] == True
    assert data['data']['id'] == task_id
    assert data['data']['title'] == 'Test Task'

def test_get_task_not_found(client):
    """Test getting a task that doesn't exist"""
    response = client.get('/api/tasks/999')
    
    assert response.status_code == 404

def test_update_task(client):
    """Test updating a task"""
    # Create a task
    task_data = {'title': 'Original Title', 'description': 'Original'}
    create_response = client.post('/api/tasks', json=task_data)
    task_id = create_response.get_json()['data']['id']
    
    # Update the task
    update_data = {'title': 'Updated Title', 'description': 'Updated'}
    response = client.put(f'/api/tasks/{task_id}', json=update_data)
    
    assert response.status_code == 200
    data = response.get_json()
    assert data['success'] == True
    assert data['data']['title'] == 'Updated Title'
    assert data['data']['description'] == 'Updated'

def test_update_task_not_found(client):
    """Test updating a task that doesn't exist"""
    update_data = {'title': 'Updated Title'}
    response = client.put('/api/tasks/999', json=update_data)
    
    assert response.status_code == 404

def test_delete_task(client):
    """Test deleting a task"""
    # Create a task
    task_data = {'title': 'Task to Delete', 'description': 'Delete me'}
    create_response = client.post('/api/tasks', json=task_data)
    task_id = create_response.get_json()['data']['id']
    
    # Delete the task
    response = client.delete(f'/api/tasks/{task_id}')
    
    assert response.status_code == 200
    data = response.get_json()
    assert data['success'] == True
    
    # Verify task is deleted
    get_response = client.get(f'/api/tasks/{task_id}')
    assert get_response.status_code == 404

def test_delete_task_not_found(client):
    """Test deleting a task that doesn't exist"""
    response = client.delete('/api/tasks/999')
    
    assert response.status_code == 404

def test_get_all_tasks(client):
    """Test getting all tasks"""
    # Create multiple tasks
    client.post('/api/tasks', json={'title': 'Task 1'})
    client.post('/api/tasks', json={'title': 'Task 2'})
    client.post('/api/tasks', json={'title': 'Task 3'})
    
    response = client.get('/api/tasks')
    
    assert response.status_code == 200
    data = response.get_json()
    assert data['success'] == True
    assert len(data['data']) == 3

# Comment CRUD Tests

def test_create_comment(client):
    """Test creating a comment for a task"""
    # First create a task
    task_data = {'title': 'Test Task'}
    create_response = client.post('/api/tasks', json=task_data)
    task_id = create_response.get_json()['data']['id']
    
    # Create a comment
    comment_data = {
        'content': 'This is a test comment',
        'author': 'Test Author'
    }
    response = client.post(f'/api/tasks/{task_id}/comments', json=comment_data)
    
    assert response.status_code == 201
    data = response.get_json()
    assert data['success'] == True
    assert data['data']['content'] == 'This is a test comment'
    assert data['data']['author'] == 'Test Author'
    assert data['data']['task_id'] == task_id

def test_create_comment_missing_content(client):
    """Test creating a comment without content (should fail)"""
    # Create a task first
    task_data = {'title': 'Test Task'}
    create_response = client.post('/api/tasks', json=task_data)
    task_id = create_response.get_json()['data']['id']
    
    # Try to create comment without content
    comment_data = {'author': 'Test Author'}
    response = client.post(f'/api/tasks/{task_id}/comments', json=comment_data)
    
    assert response.status_code == 400
    data = response.get_json()
    assert data['success'] == False

def test_create_comment_for_nonexistent_task(client):
    """Test creating a comment for a task that doesn't exist"""
    comment_data = {'content': 'Test comment'}
    response = client.post('/api/tasks/999/comments', json=comment_data)
    
    assert response.status_code == 404

def test_get_comments_for_task(client):
    """Test getting all comments for a task"""
    # Create a task and add comments
    task_data = {'title': 'Test Task'}
    create_response = client.post('/api/tasks', json=task_data)
    task_id = create_response.get_json()['data']['id']
    
    # Create multiple comments
    client.post(f'/api/tasks/{task_id}/comments', json={'content': 'Comment 1'})
    client.post(f'/api/tasks/{task_id}/comments', json={'content': 'Comment 2'})
    
    # Get all comments
    response = client.get(f'/api/tasks/{task_id}/comments')
    
    assert response.status_code == 200
    data = response.get_json()
    assert data['success'] == True
    assert len(data['data']) == 2

def test_update_comment(client):
    """Test updating a comment"""
    # Create a task and comment
    task_data = {'title': 'Test Task'}
    create_response = client.post('/api/tasks', json=task_data)
    task_id = create_response.get_json()['data']['id']
    
    comment_data = {'content': 'Original comment'}
    create_comment_response = client.post(f'/api/tasks/{task_id}/comments', json=comment_data)
    comment_id = create_comment_response.get_json()['data']['id']
    
    # Update the comment
    update_data = {'content': 'Updated comment'}
    response = client.put(f'/api/comments/{comment_id}', json=update_data)
    
    assert response.status_code == 200
    data = response.get_json()
    assert data['success'] == True
    assert data['data']['content'] == 'Updated comment'

def test_delete_comment(client):
    """Test deleting a comment"""
    # Create a task and comment
    task_data = {'title': 'Test Task'}
    create_response = client.post('/api/tasks', json=task_data)
    task_id = create_response.get_json()['data']['id']
    
    comment_data = {'content': 'Comment to delete'}
    create_comment_response = client.post(f'/api/tasks/{task_id}/comments', json=comment_data)
    comment_id = create_comment_response.get_json()['data']['id']
    
    # Delete the comment
    response = client.delete(f'/api/comments/{comment_id}')
    
    assert response.status_code == 200
    data = response.get_json()
    assert data['success'] == True
    
    # Verify comment is deleted
    get_response = client.get(f'/api/tasks/{task_id}/comments')
    assert len(get_response.get_json()['data']) == 0

def test_delete_task_cascades_comments(client):
    """Test that deleting a task also deletes its comments (cascade delete)"""
    # Create a task with comments
    task_data = {'title': 'Test Task'}
    create_response = client.post('/api/tasks', json=task_data)
    task_id = create_response.get_json()['data']['id']
    
    # Add multiple comments
    client.post(f'/api/tasks/{task_id}/comments', json={'content': 'Comment 1'})
    client.post(f'/api/tasks/{task_id}/comments', json={'content': 'Comment 2'})
    
    # Verify comments exist
    get_comments_response = client.get(f'/api/tasks/{task_id}/comments')
    assert len(get_comments_response.get_json()['data']) == 2
    
    # Delete the task
    client.delete(f'/api/tasks/{task_id}')
    
    # Verify task is deleted
    get_task_response = client.get(f'/api/tasks/{task_id}')
    assert get_task_response.status_code == 404
    
    # Verify comments were also deleted (cascade)
    # Comments should not exist anymore
    get_comments_response_after = client.get(f'/api/tasks/{task_id}/comments')
    assert get_comments_response_after.status_code == 404  # Task doesn't exist


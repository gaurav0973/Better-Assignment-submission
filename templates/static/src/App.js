import React, { Component } from 'react'
import TaskList from './components/TaskList'
import TaskForm from './components/TaskForm'

class App extends Component {
    constructor(props) {
        super(props)
        this.state = {
            tasks: [],
            loading: true,
            showTaskForm: false,
            editingTask: null
        }
    }

    componentDidMount() {
        this.loadTasks()
    }

    loadTasks() {
        var self = this;
        fetch('/api/tasks')
            .then(function(response) { return response.json(); })
            .then(function(data) {
                if (data.success) {
                    self.setState({ tasks: data.data, loading: false });
                }
            })
            .catch(function(error) {
                console.error('Error loading tasks:', error);
                self.setState({ loading: false });
            });
    }

    handleCreateTask(taskData) {
        var self = this;
        fetch('/api/tasks', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(taskData)
        })
        .then(function(response) { return response.json(); })
        .then(function(data) {
            if (data.success) {
                self.setState(function(prevState) {
                    return {
                        tasks: prevState.tasks.concat([data.data]),
                        showTaskForm: false
                    };
                });
            }
        })
        .catch(function(error) {
            console.error('Error creating task:', error);
        });
    }

    handleUpdateTask(taskId, taskData) {
        var self = this;
        fetch('/api/tasks/' + taskId, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(taskData)
        })
        .then(function(response) { return response.json(); })
        .then(function(data) {
            if (data.success) {
                self.setState(function(prevState) {
                    return {
                        tasks: prevState.tasks.map(function(task) {
                            return task.id === taskId ? data.data : task;
                        }),
                        showTaskForm: false,
                        editingTask: null
                    };
                });
            }
        })
        .catch(function(error) {
            console.error('Error updating task:', error);
        });
    }

    handleDeleteTask(taskId) {
        var self = this;
        if (window.confirm('Are you sure you want to delete this task?')) {
            fetch('/api/tasks/' + taskId, {
                method: 'DELETE'
            })
            .then(function(response) { return response.json(); })
            .then(function(data) {
                if (data.success) {
                    self.setState(function(prevState) {
                        return {
                            tasks: prevState.tasks.filter(function(task) {
                                return task.id !== taskId;
                            })
                        };
                    });
                }
            })
            .catch(function(error) {
                console.error('Error deleting task:', error);
            });
        }
    }

    handleEditTask(task) {
        this.setState({
            editingTask: task,
            showTaskForm: true
        });
    }

    handleCloseForm() {
        this.setState({
            showTaskForm: false,
            editingTask: null
        });
    }

    render() {
        const { tasks, loading, showTaskForm, editingTask } = this.state

        if (loading) {
            return (
                <div className="container mt-5">
                    <div className="text-center">
                        <div className="spinner-border" role="status">
                            <span className="sr-only">Loading...</span>
                        </div>
                        <p className="mt-2">Loading tasks...</p>
                    </div>
                </div>
            )
        }

        return (
            <div className="container mt-5">
                <div className="row">
                    <div className="col-12">
                        <div className="d-flex justify-content-between align-items-center mb-4">
                            <h1 className="mb-0">Task Manager</h1>
                            <button 
                                className="btn btn-primary"
                                onClick={() => this.setState({ showTaskForm: true })}
                            >
                                Add New Task
                            </button>
                        </div>

                        <TaskList 
                            tasks={tasks}
                            onEditTask={this.handleEditTask}
                            onDeleteTask={this.handleDeleteTask}
                            onTaskUpdate={this.loadTasks}
                        />

                        {showTaskForm && (
                            <TaskForm
                                task={editingTask}
                                onSubmit={editingTask ? 
                                    (data) => this.handleUpdateTask(editingTask.id, data) :
                                    this.handleCreateTask
                                }
                                onClose={this.handleCloseForm}
                            />
                        )}
                    </div>
                </div>
            </div>
        )
    }
}

export default App

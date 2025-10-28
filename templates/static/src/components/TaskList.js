import React, { Component } from 'react'
import CommentList from './CommentList'

class TaskList extends Component {
    constructor(props) {
        super(props)
        this.state = {
            expandedTasks: new Set()
        }
    }

    toggleTaskExpansion(taskId) {
        var self = this;
        this.setState(function(prevState) {
            var newExpanded = new Set(prevState.expandedTasks);
            if (newExpanded.has(taskId)) {
                newExpanded.delete(taskId);
            } else {
                newExpanded.add(taskId);
            }
            return { expandedTasks: newExpanded };
        });
    }

    render() {
        const { tasks, onEditTask, onDeleteTask, onTaskUpdate } = this.props
        const { expandedTasks } = this.state

        if (tasks.length === 0) {
            return (
                <div className="card">
                    <div className="card-body text-center">
                        <h5 className="card-title">No tasks yet</h5>
                        <p className="card-text text-muted">Create your first task to get started!</p>
                    </div>
                </div>
            )
        }

        return (
            <div className="row">
                {tasks.map(task => (
                    <div key={task.id} className="col-12 mb-3">
                        <div className="card">
                            <div className="card-header d-flex justify-content-between align-items-center">
                                <div>
                                    <h5 className="mb-1">{task.title}</h5>
                                    <small className="text-muted">
                                        Created: {new Date(task.created_at).toLocaleDateString()}
                                        {task.comment_count > 0 && (
                                            <span className="ml-2">
                                                ({task.comment_count} comment{task.comment_count !== 1 ? 's' : ''})
                                            </span>
                                        )}
                                    </small>
                                </div>
                                <div>
                                    <button 
                                        className="btn btn-sm btn-outline-primary mr-2"
                                        onClick={() => onEditTask(task)}
                                    >
                                        Edit
                                    </button>
                                    <button 
                                        className="btn btn-sm btn-outline-danger mr-2"
                                        onClick={() => onDeleteTask(task.id)}
                                    >
                                        Delete
                                    </button>
                                    <button 
                                        className="btn btn-sm btn-outline-secondary"
                                        onClick={() => this.toggleTaskExpansion(task.id)}
                                    >
                                        {expandedTasks.has(task.id) ? 'Hide' : 'Show'} Comments
                                    </button>
                                </div>
                            </div>
                            <div className="card-body">
                                {task.description && (
                                    <p className="card-text">{task.description}</p>
                                )}
                                
                                {expandedTasks.has(task.id) && (
                                    <CommentList 
                                        taskId={task.id}
                                        onTaskUpdate={onTaskUpdate}
                                    />
                                )}
                            </div>
                        </div>
                    </div>
                ))}
            </div>
        )
    }
}

export default TaskList

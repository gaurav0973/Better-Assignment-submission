import React, { Component } from 'react'

class TaskForm extends Component {
    constructor(props) {
        super(props)
        this.state = {
            title: props.task ? props.task.title : '',
            description: props.task ? props.task.description : ''
        }
    }

    handleSubmit(e) {
        e.preventDefault();
        var title = this.state.title;
        var description = this.state.description;
        
        if (!title.trim()) {
            alert('Title is required');
            return;
        }

        this.props.onSubmit({
            title: title.trim(),
            description: description.trim()
        });
    }

    handleChange(e) {
        var newState = {};
        newState[e.target.name] = e.target.value;
        this.setState(newState);
    }

    render() {
        const { title, description } = this.state
        const isEditing = !!this.props.task

        return (
            <div className="modal show d-block" style={{ backgroundColor: 'rgba(0,0,0,0.5)' }}>
                <div className="modal-dialog">
                    <div className="modal-content">
                        <div className="modal-header">
                            <h5 className="modal-title">
                                {isEditing ? 'Edit Task' : 'Create New Task'}
                            </h5>
                            <button 
                                type="button" 
                                className="close" 
                                onClick={this.props.onClose}
                            >
                                <span>&times;</span>
                            </button>
                        </div>
                        <form onSubmit={this.handleSubmit}>
                            <div className="modal-body">
                                <div className="form-group">
                                    <label htmlFor="title">Title *</label>
                                    <input
                                        type="text"
                                        className="form-control"
                                        id="title"
                                        name="title"
                                        value={title}
                                        onChange={this.handleChange}
                                        required
                                        placeholder="Enter task title"
                                    />
                                </div>
                                <div className="form-group">
                                    <label htmlFor="description">Description</label>
                                    <textarea
                                        className="form-control"
                                        id="description"
                                        name="description"
                                        value={description}
                                        onChange={this.handleChange}
                                        rows="3"
                                        placeholder="Enter task description (optional)"
                                    />
                                </div>
                            </div>
                            <div className="modal-footer">
                                <button 
                                    type="button" 
                                    className="btn btn-secondary" 
                                    onClick={this.props.onClose}
                                >
                                    Cancel
                                </button>
                                <button type="submit" className="btn btn-primary">
                                    {isEditing ? 'Update Task' : 'Create Task'}
                                </button>
                            </div>
                        </form>
                    </div>
                </div>
            </div>
        )
    }
}

export default TaskForm

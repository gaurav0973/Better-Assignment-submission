import React, { Component } from 'react'

class CommentForm extends Component {
    constructor(props) {
        super(props)
        this.state = {
            content: props.comment ? props.comment.content : '',
            author: props.comment ? props.comment.author : ''
        }
    }

    handleSubmit(e) {
        e.preventDefault();
        var content = this.state.content;
        var author = this.state.author;
        
        if (!content.trim()) {
            alert('Comment content is required');
            return;
        }

        this.props.onSubmit({
            content: content.trim(),
            author: author.trim() || 'Anonymous'
        });
    }

    handleChange(e) {
        var newState = {};
        newState[e.target.name] = e.target.value;
        this.setState(newState);
    }

    render() {
        const { content, author } = this.state
        const isEditing = !!this.props.comment

        return (
            <div className="card mt-3">
                <div className="card-header">
                    <h6 className="mb-0">
                        {isEditing ? 'Edit Comment' : 'Add New Comment'}
                    </h6>
                </div>
                <div className="card-body">
                    <form onSubmit={this.handleSubmit}>
                        <div className="form-group">
                            <label htmlFor="author">Author</label>
                            <input
                                type="text"
                                className="form-control"
                                id="author"
                                name="author"
                                value={author}
                                onChange={this.handleChange}
                                placeholder="Your name (optional)"
                            />
                        </div>
                        <div className="form-group">
                            <label htmlFor="content">Comment *</label>
                            <textarea
                                className="form-control"
                                id="content"
                                name="content"
                                value={content}
                                onChange={this.handleChange}
                                rows="3"
                                required
                                placeholder="Write your comment..."
                            />
                        </div>
                        <div className="d-flex justify-content-end">
                            <button 
                                type="button" 
                                className="btn btn-secondary mr-2" 
                                onClick={this.props.onClose}
                            >
                                Cancel
                            </button>
                            <button type="submit" className="btn btn-primary">
                                {isEditing ? 'Update Comment' : 'Add Comment'}
                            </button>
                        </div>
                    </form>
                </div>
            </div>
        )
    }
}

export default CommentForm

import React, { Component } from 'react'
import CommentForm from './CommentForm'

class CommentList extends Component {
    constructor(props) {
        super(props)
        this.state = {
            comments: [],
            loading: true,
            showCommentForm: false,
            editingComment: null
        }
    }

    componentDidMount() {
        this.loadComments()
    }

    loadComments() {
        var self = this;
        fetch('/api/tasks/' + this.props.taskId + '/comments')
            .then(function(response) { return response.json(); })
            .then(function(data) {
                if (data.success) {
                    self.setState({ comments: data.data, loading: false });
                }
            })
            .catch(function(error) {
                console.error('Error loading comments:', error);
                self.setState({ loading: false });
            });
    }

    handleCreateComment(commentData) {
        var self = this;
        fetch('/api/tasks/' + this.props.taskId + '/comments', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(commentData)
        })
        .then(function(response) { return response.json(); })
        .then(function(data) {
            if (data.success) {
                self.setState(function(prevState) {
                    return {
                        comments: prevState.comments.concat([data.data]),
                        showCommentForm: false
                    };
                });
                self.props.onTaskUpdate();
            }
        })
        .catch(function(error) {
            console.error('Error creating comment:', error);
        });
    }

    handleUpdateComment(commentId, commentData) {
        var self = this;
        fetch('/api/comments/' + commentId, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(commentData)
        })
        .then(function(response) { return response.json(); })
        .then(function(data) {
            if (data.success) {
                self.setState(function(prevState) {
                    return {
                        comments: prevState.comments.map(function(comment) {
                            return comment.id === commentId ? data.data : comment;
                        }),
                        showCommentForm: false,
                        editingComment: null
                    };
                });
            }
        })
        .catch(function(error) {
            console.error('Error updating comment:', error);
        });
    }

    handleDeleteComment(commentId) {
        var self = this;
        if (window.confirm('Are you sure you want to delete this comment?')) {
            fetch('/api/comments/' + commentId, {
                method: 'DELETE'
            })
            .then(function(response) { return response.json(); })
            .then(function(data) {
                if (data.success) {
                    self.setState(function(prevState) {
                        return {
                            comments: prevState.comments.filter(function(comment) {
                                return comment.id !== commentId;
                            })
                        };
                    });
                    self.props.onTaskUpdate();
                }
            })
            .catch(function(error) {
                console.error('Error deleting comment:', error);
            });
        }
    }

    handleEditComment(comment) {
        this.setState({
            editingComment: comment,
            showCommentForm: true
        });
    }

    handleCloseForm() {
        this.setState({
            showCommentForm: false,
            editingComment: null
        });
    }

    render() {
        const { comments, loading, showCommentForm, editingComment } = this.state

        return (
            <div className="mt-3">
                <div className="d-flex justify-content-between align-items-center mb-3">
                    <h6 className="mb-0">Comments</h6>
                    <button 
                        className="btn btn-sm btn-outline-primary"
                        onClick={() => this.setState({ showCommentForm: true })}
                    >
                        Add Comment
                    </button>
                </div>

                {loading ? (
                    <div className="text-center">
                        <div className="spinner-border spinner-border-sm" role="status">
                            <span className="sr-only">Loading...</span>
                        </div>
                    </div>
                ) : comments.length === 0 ? (
                    <p className="text-muted">No comments yet. Be the first to comment!</p>
                ) : (
                    <div className="list-group">
                        {comments.map(comment => (
                            <div key={comment.id} className="list-group-item">
                                <div className="d-flex justify-content-between align-items-start">
                                    <div className="flex-grow-1">
                                        <p className="mb-1">{comment.content}</p>
                                        <small className="text-muted">
                                            By {comment.author} on {new Date(comment.created_at).toLocaleString()}
                                        </small>
                                    </div>
                                    <div>
                                        <button 
                                            className="btn btn-sm btn-outline-secondary mr-1"
                                            onClick={() => this.handleEditComment(comment)}
                                        >
                                            Edit
                                        </button>
                                        <button 
                                            className="btn btn-sm btn-outline-danger"
                                            onClick={() => this.handleDeleteComment(comment.id)}
                                        >
                                            Delete
                                        </button>
                                    </div>
                                </div>
                            </div>
                        ))}
                    </div>
                )}

                {showCommentForm && (
                    <CommentForm
                        comment={editingComment}
                        onSubmit={editingComment ? 
                            (data) => this.handleUpdateComment(editingComment.id, data) :
                            this.handleCreateComment
                        }
                        onClose={this.handleCloseForm}
                    />
                )}
            </div>
        )
    }
}

export default CommentList

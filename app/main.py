from flask import Blueprint, render_template, request, redirect, url_for, flash, send_from_directory, abort
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from app.models import Document, db
import os
from datetime import datetime
from app.forms import DocumentForm

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return redirect(url_for('auth.login'))

@main_bp.route('/dashboard')
@login_required
def dashboard():
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    
    query = Document.query.filter_by(user_id=current_user.id)
    if search:
        query = query.filter(
            (Document.title.ilike(f'%{search}%')) | 
            (Document.description.ilike(f'%{search}%')) |
            (Document.tags.ilike(f'%{search}%'))
        )
    
    documents = query.order_by(Document.upload_date.desc()).paginate(page=page, per_page=10)
    return render_template('dashboard.html', documents=documents, search=search)

@main_bp.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    form = DocumentForm()
    if form.validate_on_submit():
        file = form.file.data
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            unique_filename = f"{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}_{filename}"
            file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], unique_filename)
            file.save(file_path)
            
            document = Document(
                title=form.title.data,
                description=form.description.data,
                filename=unique_filename,
                file_path=file_path,
                category=form.category.data,
                tags=form.tags.data,
                user_id=current_user.id
            )
            db.session.add(document)
            db.session.commit()
            flash('Document uploaded successfully!', 'success')
            return redirect(url_for('main.dashboard'))
    return render_template('upload.html', form=form)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

@main_bp.route('/download/<int:doc_id>')
@login_required
def download(doc_id):
    doc = Document.query.get_or_404(doc_id)
    if doc.user_id != current_user.id:
        abort(403)
    return send_from_directory(os.path.dirname(doc.file_path), os.path.basename(doc.file_path), as_attachment=True)

@main_bp.route('/delete/<int:doc_id>')
@login_required
def delete(doc_id):
    doc = Document.query.get_or_404(doc_id)
    if doc.user_id != current_user.id:
        abort(403)
    try:
        os.remove(doc.file_path)
    except:
        pass
    db.session.delete(doc)
    db.session.commit()
    flash('Document deleted successfully.', 'success')
    return redirect(url_for('main.dashboard'))
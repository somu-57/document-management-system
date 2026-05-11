from app import create_app, db
from app.models import User

app = create_app()

@app.cli.command('create-admin')
def create_admin():
    """Create admin user."""
    if not User.query.filter_by(username='admin').first():
        admin = User(username='admin', email='admin@example.com', is_admin=True)
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print('Admin user created!')

if __name__ == '__main__':
    app.run(debug=True)
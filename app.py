from flask import Flask

from config import Config
from database.database import init_db
from models.student import Student
from models.user import User
from models.audit import Audit
from routes.auth import auth
from routes.dashboard import dashboard_bp
from routes.student import student_bp
from routes.user import user_bp
from routes.faculty import faculty_bp
from flask import Blueprint, app, render_template, session

from models.student import Student
from extensions import mail

app = Flask(__name__)

app.config.from_object(Config)

app.secret_key = Config.SECRET_KEY

mail.init_app(app)

init_db()

# Register Blueprints
app.register_blueprint(auth)
app.register_blueprint(dashboard_bp)
app.register_blueprint(student_bp)
app.register_blueprint(user_bp)
app.register_blueprint(faculty_bp)





@app.errorhandler(404)
def page_not_found(error):
    return "<h2>404 - Page Not Found</h2>", 404


@app.errorhandler(500)
def internal_server_error(error):
    return "<h2>500 - Internal Server Error</h2>", 500


if __name__ == "__main__":
    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )
    
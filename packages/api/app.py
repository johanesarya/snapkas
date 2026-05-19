from flask import Flask, jsonify
from flask_cors import CORS
from flask_migrate import Migrate
from config import Config
from models import db
from routes import api_bp

migrate = Migrate()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    CORS(app)
    db.init_app(app)
    migrate.init_app(app, db)

    # Register blueprints
    app.register_blueprint(api_bp, url_prefix='/api')

    @app.route('/api/ping', methods=['GET'])
    def ping():
        return jsonify({"status": "success", "message": "Pong!"})

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)

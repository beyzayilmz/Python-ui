from flask import Flask, render_template
from .routes.web import web_routes

def create_app() -> Flask:
    app = Flask(__name__)

    # Register blueprints
    app.register_blueprint(web_routes)

    @app.route('/')
    def index():
        return render_template('index.html')

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
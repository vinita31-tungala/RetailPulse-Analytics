from flask import Flask, jsonify
from src.api.routes import api


# =====================================================
# CREATE FLASK APP
# =====================================================

def create_app():

    app = Flask(__name__)

    # Register Blueprint
    app.register_blueprint(
        api,
        url_prefix="/api"
    )

    # Health Check Route
    @app.route("/")
    def home():
        return jsonify({
            "message": "Retail Analytics API Running"
        })

    return app


# =====================================================
# MAIN ENTRY
# =====================================================

app = create_app()

if __name__ == "__main__":

    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )

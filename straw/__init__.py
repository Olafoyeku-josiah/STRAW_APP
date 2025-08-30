from flask import Flask
from flask_sqlalchemy import SQLAlchemy
#from flask_jwt_extended import JWTManager
from flask_migrate import Migrate

db =SQLAlchemy()
migrate=Migrate()
#jwt=JWTManager()



def create_straw_app():

    app=Flask(__name__)
    #app.config.from_oject(config_class)
    app.config['SQLALCHEMY_DATABASE_URI']=''
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    Migrate.init_app(app, db)
    #jwt.init_app(app)

    from straw import models 
    from routes import analytics_bp, appointments_bp, auth_bp, campaigns_bp, customers_bp, leads_bp, settings_bp
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(appointments_bp, url_prefix='/api/appointments')
    app.register_blueprint(analytics_bp, url_prefix='/api/analytics')
    app.register_blueprint(customers_bp, url_prefix='/api/customers')
    app.register_blueprint(campaigns_bp, url_prefix='/api/campaigns')
    app.register_blueprint(leads_bp, url_prefix='/api/leads')
    app.register_blueprint(settings_bp, url_prefix='/api/settings')





    return app
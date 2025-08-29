"""Application code."""

import connexion
import logging
import os
from models.database import ods_db 

######################################
#### Application Factory Function ####
######################################

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def create_app(config_object=None):
    #initialize flask application
    app = connexion.App(__name__, specification_dir='openapi/') 
    #load config class    
    app.app.config.from_object(config_object)
    #logger.info(f"Configuration: {config_object!r}")
    #initialize extensions
    initialize_extensions(app.app,config_object.COPY_TO_TMP)
    #add api with open api file
    app.add_api('api.yaml', arguments={'title': 'ods-product-lambda-api'}, pythonic_params=True)  
    # return created flask application
    return app

##########################
#### Helper Functions ####
##########################

def initialize_extensions(app,copy_to_tmp):
    # Since the application instance is now created, pass it to each Flask
    # extension instance to bind it to the Flask application instance (app)  
    ods_db.init_yaml(api_spec_path=os.path.join(os.path.dirname(__file__), "openapi/api.yaml"), copy_to_tmp=copy_to_tmp)
    ods_db.ods_db.init_app(app)
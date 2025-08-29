import os
from datetime import date
from apig_wsgi import make_lambda_handler
from app import create_app,ods_db
from config import Config
from open_alchemy import models

#get config
local_config = Config()
# Call the application factory function to construct a Flask application
app = create_app(local_config)

if __name__ == '__main__':   
    #run flask app    
    app.run(port=8080)
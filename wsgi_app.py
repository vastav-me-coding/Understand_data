from apig_wsgi import make_lambda_handler
from app import create_app
from config import LambdaConfig

#get config
lambda_config = LambdaConfig()
# Call the application factory function to construct a Flask application
app = create_app(lambda_config)

# invoke lambda handler 
lambda_handler = make_lambda_handler(app.app)
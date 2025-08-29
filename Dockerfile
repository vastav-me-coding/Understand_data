FROM docker-dev-local.repo.eap.aon.com/affinity/python-lambda:3.8

COPY requirements.txt ./
RUN python3 -m pip install --upgrade -r requirements.txt

COPY src/*.py ./
COPY src/controllers/*.py ./controllers/
COPY src/helpers/*.py ./helpers/
COPY src/models/*.py ./models/
COPY src/services/*.py ./services/
COPY src/openapi/*.yaml ./openapi/

CMD ["wsgi_app.lambda_handler"]
import os
import sys
import shutil
import json
import logging

from helpers.secrets_manager import get_secret

class Config(object):
    DEBUG = True
    SQLALCHEMY_TRACK_MODIFICATIONS = True
    COPY_TO_TMP = False

    def __init__(self):
        os.environ["RDS_SECRETS_MANAGER_ID"] = "arn:aws:secretsmanager:us-east-1:968921834094:secret:affinity-ods2-ar4262-dv001-rds-master-credentials-169S6S"
        os.environ["AWS_REGION"] = "us-east-1"
        os.environ['RDS_HOST'] = "affinity-ods2-develop.cluster-cj3qp6qspcpk.us-east-1.rds.amazonaws.com"
        os.environ['RDS_DB_NAME'] = "ods"
        os.environ['LAMBDA_ACCESS_KEY'] = "changeme"
        os.environ['OKTA_AUTH_ISSUER'] = "https://aon-asc.oktapreview.com/oauth2/aust5mchvp5l4CRPa0h7"
        os.environ['OKTA_AUTH_AUDIENCE'] = "http://usmrdwbs252v:10000"
        self._db_secret = json.loads(get_secret(secret_name=os.environ["RDS_SECRETS_MANAGER_ID"], region_name=os.environ["AWS_REGION"]))
        self._rds_host = os.environ['RDS_HOST']
        self._rds_db_name = os.environ['RDS_DB_NAME']

    @property
    def SQLALCHEMY_DATABASE_URI(self):
        return f"mysql+pymysql://{self._db_secret['username']}:{self._db_secret['password']}@{self._rds_host}/{self._rds_db_name}"

class LambdaConfig(object):
    DEBUG = False
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    COPY_TO_TMP = True

    def __init__(self):
        self._db_secret = json.loads(get_secret(secret_name=os.environ["RDS_SECRETS_MANAGER_ID"], region_name=os.environ["AWS_REGION"]))
        self._rds_host = os.environ['RDS_HOST']
        self._rds_db_name = os.environ['RDS_DB_NAME']

    @property
    def SQLALCHEMY_DATABASE_URI(self):
        return f"mysql+pymysql://{self._db_secret['username']}:{self._db_secret['password']}@{self._rds_host}/{self._rds_db_name}"
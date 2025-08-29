import boto3
import os
import base64
import logging
import json
import jwt
from connexion.exceptions import OAuthProblem
from helpers.secrets_manager import get_secret

lambda_secret = {
    'lambda_access_key': os.environ['LAMBDA_ACCESS_KEY'],
    'okta_auth_issuer': os.environ['OKTA_AUTH_ISSUER'],
    'okta_auth_audience': os.environ['OKTA_AUTH_AUDIENCE']
}

jwks_client = jwt.PyJWKClient(f"{lambda_secret['okta_auth_issuer']}/v1/keys")

def apikey_auth(token, required_scopes):
    tokens = token.split("||")
    if lambda_secret['lambda_access_key'] not in tokens:
        raise OAuthProblem('Invalid Access Key')
    return {}

def jwt_auth(token, required_scopes):
    try:
        signing_key = jwks_client.get_signing_key_from_jwt(token)
        data = jwt.decode(token, signing_key.key, algorithms=["RS256"], audience=lambda_secret['okta_auth_audience'])
        return data
    except Exception as e:
        raise OAuthProblem('Invalid Access Token')
environment = "develop"
account_id = "968921834094"
private_subnet_0_name = "AWS-AFFINITY-US-DEVI1-VDC-PrivateSubnet0"
security_group_web_name = "DEVINT-AON-WEB-ACCESS"
security_group_app_common_name = "DEVINT-COMMON-APP-ACCESS"
vpc_id = "vpc-0ced58fcc9c685c28"
region = "us-east-1"
appid = "AR4262-DV"

kms_key_id="a7e9e213-4086-48cf-af1e-918e65c5f390"
lambda_name = "policy-v2"
lambda_execution_role_name = "lambda-iam-role-affinity-ods-develop"
lambda_execution_role_arn = "arn:aws:iam::968921834094:role/app/lambda-iam-role-affinity-ods-develop"
image_uri = "968921834094.dkr.ecr.us-east-1.amazonaws.com/affinity-ods-develop-lambda-oci-repo-retail_broker_contact_oci:latest"
rds_credentials_secret_arn = "arn:aws:secretsmanager:us-east-1:968921834094:secret:affinity-ods2-ar4262-dv001-rds-master-credentials-169S6S"
rds_cluster_endpoint = "affinity-ods2-develop.cluster-cj3qp6qspcpk.us-east-1.rds.amazonaws.com"

authorizer_lambda_image = "968921834094.dkr.ecr.us-east-1.amazonaws.com/affinity-ods-develop-lambda-oci-repo-api_lambda_authorizer@sha256:73fdea172cf59c6ee1aff7964ce46329471d6418f240b0affff1db37edffc34e"
okta_auth_issuer = "https://aon-asc.oktapreview.com/oauth2/aust5mchvp5l4CRPa0h7"
okta_auth_audience = "http://usmrdwbs252v:10000"

deployments = {
     ods_aws_lambda_apis_multiple = {
        "r112" = {
            enabled = true
            overrides = {
                appid = "AR4262-DV001"
            }
        }
    }
}
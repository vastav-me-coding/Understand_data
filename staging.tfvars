// config/develop.tfvars
environment         = "staging"
app_name = "affinity-ods"
project = "affinity-ods"
account_id          = "948273211232"
private_subnet_0_name = "AWS-Affinity-US-Staginge1-PrivateSubnet0"
security_group_web_name = "AWS-Affinity-US-Staginge1-AON-WEB-ACCESS"
security_group_app_common_name = "AWS-Affinity-US-Staginge1-COMMON-APP-ACCESS"
vpc_id              = "vpc-0fe42a8cd01d709d0"
region              = "us-east-1"

kms_key_id = "046f32d9-58c4-4c5c-b44d-5605e9fdbccd"
lambda_name = "policy-v2"
lambda_execution_role_name = "affinity-ods-ar4262-sg001-lambda-role"
lambda_execution_role_arn = "arn:aws:iam::948273211232:role/app/affinity-ods-ar4262-sg001-lambda-role"
image_uri = "948273211232.dkr.ecr.us-east-1.amazonaws.com/affinity-ods-ar4262-sg001-policy-v2:latest"
rds_credentials_secret_arn = "arn:aws:secretsmanager:us-east-1:948273211232:secret:rds-master-credentials-secret-affinity-ods2-staging-E2YKEk"
rds_cluster_endpoint = "affinity-ods2-staging.cluster-csllwxc3aae4.us-east-1.rds.amazonaws.com"

authorizer_lambda_image = "948273211232.dkr.ecr.us-east-1.amazonaws.com/affinity-ods-ar4262-sg001-api-lambda-authorizer@sha256:b677ad6df828b86ef5990e7836087e56cf893dc7c20279ae0ea8c7283e90d09c"
okta_auth_issuer = "https://aon-asc.oktapreview.com/oauth2/aust5mchvp5l4CRPa0h7"
okta_auth_audience = "http://usmrdwbs252v:10000"

deployments = {
    ods_aws_lambda_apis_multiple = {
        blue = {
            enabled = true
            overrides = {
                appid = "AR4262-SG001"
            }
        }
        green = {
            enabled = false
            overrides = {
                appid = "AR4262-SG002"
            }
        }
    }
}

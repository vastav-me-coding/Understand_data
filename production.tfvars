// config/develop.tfvars
environment         = "production"
app_name = "affinity-ods"
account_id          = "377633137458"
private_subnet_0_name = "AWS-Affinity-US-Prode1-PrivateSubnet0"
security_group_web_name = "AWS-Affinity-US-Prode1-AON-WEB-ACCESS"
security_group_app_common_name = "AWS-Affinity-US-Prode1-COMMON-APP-ACCESS"
vpc_id              = "vpc-0411cd07123d2ba4d"
region              = "us-east-1"
appid = "AR4262-PR001"

kms_key_id = "b9aebd01-9adb-4288-a192-759ea191b693"
lambda_name = "policy-v2"
lambda_execution_role_name = "affinity-ods-ar4262-pr001-lambda-role"
lambda_execution_role_arn = "arn:aws:iam::377633137458:role/app/affinity-ods-ar4262-pr001-lambda-role"
image_uri = "377633137458.dkr.ecr.us-east-1.amazonaws.com/affinity-ods-ar4262-pr001-policy-v2:latest"
rds_credentials_secret_arn = "arn:aws:secretsmanager:us-east-1:377633137458:secret:rds-master-credentials-secret-affinity-ods-NX0yOz"
rds_cluster_endpoint = "affinity-ods.cluster-cyfwyevzbce3.us-east-1.rds.amazonaws.com"

authorizer_lambda_image = "377633137458.dkr.ecr.us-east-1.amazonaws.com/affinity-ods-ar4262-pr001-api-lambda-authorizer@sha256:b1062e8abd8bb11ee27800b7ca82f1b0022e096f8ac43a62ea07b78c6afb1049"
okta_auth_issuer = "https://aon-asc.okta.com/oauth2/aus2jctvydBkuOmch4x7"
okta_auth_audience = "http://agmc2vxka6:100"

deployments = {
    ods_aws_lambda_apis_multiple = {
        blue = {
            enabled = true
            overrides = {
                appid = "AR4262-PR001"
            }
        }
        green = {
            enabled = false
            overrides = {
                appid = "AR4262-PR002"
            }
        }
    }
}

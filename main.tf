terraform {
  backend "s3" {
    encrypt = true
  }
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "< 5.0"
    }
  }
}

// provider "aws" {
//  region = var.region
//  version = "3.36.0"
// }

module "ods_aws_lambda_apis_multiple" {
  source = "git::https://gitlab.com/aon/affinity/ods/ods_gitlabterraformmodules.git//modules/module-factory"

  module_name = "ods-aws-lambda-api"
  
  config = {
    app_name = "affinity-ods"
    project = "affinity-ods"
    account_id = var.account_id
    region = var.region
    appid = var.appid
    environment = var.environment

    create_lambda_role = false
    create_ecr_repositories = false
    create_lambdas = true
    create_apis = false
    create_public_apis = false
    create_api_authorizers = false
    update_api_authorizers = false
    create_lambda_function_url = true

    ecr_repository_names = []
    kms_key_id = var.kms_key_id
    
    // lambdas
    lambdas = {
      "policy-v2" = {
        image_uri = var.image_uri
        lambda_execution_role_name = var.lambda_execution_role_name
        timeout = 30
        memory_size = 7168
        use_kms_cmk = true
        environment_variables = {
          RDS_SECRETS_MANAGER_ID = var.rds_credentials_secret_arn
          RDS_DB_NAME = "ods"
          RDS_HOST = var.rds_cluster_endpoint
          OKTA_AUTH_AUDIENCE = var.okta_auth_audience
          OKTA_AUTH_ISSUER = var.okta_auth_issuer
        }
        vpc_config = {
          security_group_names = tolist([var.security_group_web_name, var.security_group_app_common_name])
          subnet_names = tolist([var.private_subnet_0_name])
          vpc_id = var.vpc_id
        }
        publish = true
      }
    }
    
    // apis
    apis = {}
  }

  deployments = lookup(var.deployments, "ods_aws_lambda_apis_multiple", {
    blue = { 
      enabled = true
      overrides = {
        appid = "AR4262"
      }
    }
  })
}

output "api_access_keys" {
  value = module.ods_aws_lambda_apis_multiple.api_access_keys
  sensitive = true
}


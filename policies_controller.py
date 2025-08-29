import logging
import json
import sys
from app import ods_db
from services.policies_services import search_policy_service, patch_policy_service, get_policy_service

logger = logging.getLogger()
logger.setLevel(logging.INFO)
def get_version():   
    logger.info("api.get_version")
    logger.info(sys.version)
    logger.info(f'Database Connection: {ods_db.ods_db!r}')

    return (
        {
            "api_version": "0.0.4",
            "release": "1.1.4"
        },
        200,
        {"Content-Type": "application/json"}
    )

def get_policy(policy_id=None):
   policy = get_policy_service(policy_id)   
   if policy is None:
        return (
            {"detail": "Policy with id: {policy_id} not found".format(policy_id=policy_id)},
            404,
            {"Content-Type": "application/json"}
        )
   else:
        return (
            policy.to_dict(),
            200,
            {"Content-Type": "application/json"}
        )

def search_policy(ods_policy_id=None, source_policy_id=None, policy_id=None, source_agency_id=None, source_agency_contact_id=None, source_customer_id=None, source_customer_contact_id=None, product_id=None, effective_date=None, limit=100):  
    return (
        search_policy_service(ods_policy_id, source_policy_id, policy_id,source_agency_id,source_agency_contact_id,source_customer_id,source_customer_contact_id,product_id,effective_date,limit),
        200,
        {"Content-Type": "application/json"}
    )

def patch_policy(policy=None, policy_id=None):
    return (
        patch_policy_service(policy=policy, policy_id=policy_id),
        200,
        {"Content-Type": "application/json"}
    )
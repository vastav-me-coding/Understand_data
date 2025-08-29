import logging
import json
from open_alchemy import models
from app import ods_db
from sqlalchemy.exc import SQLAlchemyError
import pandas as pd
import numpy as np

logger = logging.getLogger()
logger.setLevel(logging.INFO)
def to_dict(obj):
    d = {}
    for column in obj.__table__.columns:
        d[column.name] = getattr(obj, column.name)
    return d

def query_update_dict(dict, obj):
    d = {}
    for column in obj.__table__.columns:
        if column.name in dict:
            d[column.name] = dict[column.name]
        else:
            d[column.name] = getattr(obj, column.name)
    return d

def get_policy_service(policy_id=None):
    try : 
        return get(policy_id).first()
    except SQLAlchemyError as e :
        raise e 

def get(policy_id):
    sql =  ods_db.ods_db.session.query(models.policy) 
    if policy_id and policy_id.strip():
        sql = sql.filter(models.policy.ods_policy_id==policy_id) 
        
    if sql.first() is None:
        sql =  ods_db.ods_db.session.query(models.policy)
        if policy_id and policy_id.strip():
            sql = sql.filter(models.policy.NaveegoReplicationRecordId==policy_id)
        
    return sql

def search_policy_service(ods_policy_id=None, source_policy_id=None, policy_id=None, source_agency_id=None, source_agency_contact_id=None, source_customer_id=None, source_customer_contact_id=None, product_id=None, effective_date=None, limit=100):   
    try :  
        sql = search(ods_policy_id, source_policy_id, policy_id, source_agency_id, source_agency_contact_id, source_customer_id,source_customer_contact_id, product_id, effective_date)
        
        policies = pd.read_sql(sql.limit(limit).statement, con=ods_db.ods_db.session.bind)
        
        policies['effective_date'] = pd.to_datetime(policies['effective_date'], errors='coerce')
        policies['invoice_date'] = pd.to_datetime(policies['invoice_date'], errors='coerce')
        policies['cancel_date'] = pd.to_datetime(policies['cancel_date'], errors='coerce')
        policies['expiration_date'] = pd.to_datetime(policies['expiration_date'], errors='coerce')
        policies['original_effective_date'] = pd.to_datetime(policies['original_effective_date'], errors='coerce')

        return policies.replace({np.nan: None}).to_dict(orient='records')

    except SQLAlchemyError as e :
        raise e   

def patch_policy_service(policy=None, policy_id=None):
    try:       
        policy_dict = policy if type(policy) is dict else json.loads(str(policy))
        sql = get(policy_id)

        sql.update(query_update_dict(obj=models.policy, dict=policy_dict))    
        ods_db.ods_db.session.commit()

        return {}
    except SQLAlchemyError as e:
        raise e

def search(ods_policy_id=None, source_policy_id=None, policy_id=None, source_agency_id=None, source_agency_contact_id=None, source_customer_id=None,source_customer_contact_id=None, product_id=None, effective_date=None):
    sql = ods_db.ods_db.session.query(models.policy)
       
    if ods_policy_id and ods_policy_id.strip():
        sql = sql.filter(models.policy.ods_policy_id==ods_policy_id)
    if source_policy_id and source_policy_id.strip():
        sql = sql.filter(models.policy.source_policy_id==source_policy_id)
    if policy_id and policy_id.strip():
        sql = sql.filter(models.policy.policy_id==policy_id)
    if source_agency_id and source_agency_id.strip():
        sql = sql.filter(models.policy.source_agency_id==source_agency_id)
    if source_agency_contact_id and source_agency_contact_id.strip():
        sql = sql.filter(models.policy.source_agency_contact_id==source_agency_contact_id)
    if source_customer_id and len(source_customer_id)>0:
        sql = sql.filter(models.policy.source_customer_id.in_(tuple(source_customer_id)))
    if source_customer_contact_id and len(source_customer_contact_id)>0:
        sql = sql.filter(models.policy.source_customer_contact_id.in_(tuple(source_customer_contact_id)))
    if product_id and len(product_id)>0:
        sql = sql.filter(models.policy.product_id.in_(tuple(product_id))) 
    if effective_date:
        sql = sql.filter(models.policy.effective_date==effective_date)

    return sql
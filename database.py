"""Setup for the database."""

import os
import uuid
import shutil

from flask_sqlalchemy import SQLAlchemy
from open_alchemy import init_yaml

class Database(object):
    def __init__(self):
        self._id = uuid.uuid4()
        self._ods_db = SQLAlchemy()

    @property
    def ods_db(self):
        return self._ods_db
    
    def init_yaml(self, api_spec_path=None, copy_to_tmp=True):
        # Construct models
        if copy_to_tmp:
            shutil.copy(api_spec_path, "/tmp/api.yaml")
            init_yaml("/tmp/api.yaml", base=self._ods_db.Model)
        else:
            init_yaml(api_spec_path, base=self._ods_db.Model)

    def __repr__(self):
        return repr(f'id: {self._id}, db: {self._ods_db}')


# intialize db
ods_db = Database()
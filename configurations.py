import os

class BaseConfig(object):
    '''
    Base config class
    '''
    DEBUG = True
    TESTING = False
    SQLALCHEMY_DATABASE_URI = 'sqlite:///tasks.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class ProductionConfig(BaseConfig):
    """
    Production specific config
    """
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = 'sqlite:///tasks_production.db'

class DevelopmentConfig(BaseConfig):
    """
    Development environment specific configuration
    """
    DEBUG = True
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///tasks.db'
class Config(object):
    DEBUG = False
    SEASON = '2027'

class ProductionConfig(Config):
    DEBUG = False

class DevelopmentConfig(Config):
    DEBUG = True

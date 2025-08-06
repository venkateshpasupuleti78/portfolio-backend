INSTALLED_APPS = ['rest_framework', 'portfolio']
DATABASES = {'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': 'db.sqlite3'}}
ROOT_URLCONF = 'portfolio_api.urls'
SECRET_KEY = 'devkey'
DEBUG = True
ALLOWED_HOSTS = ['*']
MIDDLEWARE = []
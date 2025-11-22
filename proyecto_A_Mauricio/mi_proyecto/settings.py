SECRET_KEY="dummy"
DEBUG=True
ALLOWED_HOSTS=[]

INSTALLED_APPS=[
    'principal',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

ROOT_URLCONF='mi_proyecto.urls'
WSGI_APPLICATION='mi_proyecto.wsgi.application'

TEMPLATES=[{
    'BACKEND':'django.template.backends.django.DjangoTemplates',
    'DIRS':[],
    'APP_DIRS':True,
    'OPTIONS':{},
}]

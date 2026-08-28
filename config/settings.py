"""
Configuracao do projeto Minha Saude Feminina - API + Painel de gestao.

Ambiente de desenvolvimento/demonstracao academica (Curricularizacao da Extensao).
NAO usar estes valores em producao.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-w4kvq^hsyx+^zuu$lhb+l!z-3m$%s#+m_*d=ywlt%wuc3yi0qa'

DEBUG = True

# Aberto porque o app roda em emulador (10.0.2.2) ou aparelho fisico na LAN.
# Sem isso o Django devolve 400 Bad Request para o celular.
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'rest_framework',
    'corsheaders',
    'django_ckeditor_5',

    'articles',
    'panel',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'pt-br'
TIME_ZONE = 'America/Sao_Paulo'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/painel/'
LOGOUT_REDIRECT_URL = '/accounts/login/'

# --- Django REST Framework -------------------------------------------------
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
        'rest_framework.renderers.BrowsableAPIRenderer',
    ],
}

# App nativo nao aplica CORS, mas isso libera o Flutter Web durante a demo.
CORS_ALLOW_ALL_ORIGINS = DEBUG

# --- CKEditor 5 ------------------------------------------------------------
# Toolbar cobre exatamente o que a Entrega 1 exige: titulos, cores, negrito,
# italico, listas, imagens e videos.
CKEDITOR_5_FILE_STORAGE = 'django.core.files.storage.FileSystemStorage'
# Padrao do pacote e 'staff'; 'authenticated' evita upload falhar em conta
# de editor sem flag de staff.
CKEDITOR_5_FILE_UPLOAD_PERMISSION = 'authenticated'
CKEDITOR_5_UPLOAD_FILE_TYPES = ['jpg', 'jpeg', 'png', 'gif', 'webp']

customColorPalette = [
    {'color': '#C43A4A', 'label': 'Primaria'},
    {'color': '#C56682', 'label': 'Secundaria'},
    {'color': '#E7A48C', 'label': 'Terciaria'},
    {'color': '#FBD9E5', 'label': 'Rosa claro'},
    {'color': '#3D1A20', 'label': 'Texto'},
]

CKEDITOR_5_CONFIGS = {
    'article': {
        'language': 'pt-br',
        'toolbar': [
            'heading', '|',
            'bold', 'italic', 'underline', 'strikethrough', '|',
            'fontColor', 'fontBackgroundColor', 'fontSize', '|',
            'bulletedList', 'numberedList', 'blockQuote', '|',
            'link', 'imageUpload', 'mediaEmbed', 'insertTable', '|',
            'alignment', 'horizontalLine', '|',
            'undo', 'redo', 'sourceEditing',
        ],
        'image': {
            'toolbar': [
                'imageTextAlternative', '|',
                'imageStyle:alignLeft', 'imageStyle:full', 'imageStyle:alignRight',
            ],
            'styles': ['full', 'alignLeft', 'alignRight'],
        },
        'table': {
            'contentToolbar': ['tableColumn', 'tableRow', 'mergeTableCells'],
        },
        'heading': {
            'options': [
                {'model': 'paragraph', 'title': 'Paragrafo', 'class': 'ck-heading_paragraph'},
                {'model': 'heading2', 'view': 'h2', 'title': 'Titulo 1', 'class': 'ck-heading_heading2'},
                {'model': 'heading3', 'view': 'h3', 'title': 'Titulo 2', 'class': 'ck-heading_heading3'},
                {'model': 'heading4', 'view': 'h4', 'title': 'Titulo 3', 'class': 'ck-heading_heading4'},
            ]
        },
        'fontColor': {'colors': customColorPalette},
        'fontBackgroundColor': {'colors': customColorPalette},
    },
}

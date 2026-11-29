"""
Django settings for potagerpartage project.
"""
from gettext import gettext as _
import os
from pathlib import Path

from django.utils.translation import gettext_lazy as _

from juntagrico import defaults

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('JUNTAGRICO_SECRET_KEY')

DEBUG = os.environ.get("JUNTAGRICO_DEBUG", 'False')=='True'

if not DEBUG:
    ALLOWED_HOSTS = [' juntagrico.potager-partage.ch', 'potagerpartage.juntagrico.science']

ADMINS = (
    ('Admin', os.environ.get('JUNTAGRICO_ADMIN_EMAIL')),
)
MANAGERS = ADMINS

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'simple': {'format': '[%(asctime)s] %(levelname)s %(message)s'}
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
        }
    },
    'loggers': {
        '': {
            'handlers': ['console'],
            'level': 'WARNING',
        },
    },
}

# Application definition

INSTALLED_APPS = [
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.sites',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'modeltranslation',
    'juntagrico.apps.JuntagricoAdminConfig',
    'potagerpartage',
    'juntagrico_translations',
    'juntagrico_billing',
    'juntagrico_contribution',
    'juntagrico_webdav',
    'juntagrico',
    'import_export',
    'impersonate',
    'crispy_forms',
    'crispy_bootstrap4',
    'adminsortable2',
    'polymorphic',
    'django_select2',
    'djrichtextfield',
]

# juntagrico_webdav is a third-party app, so we can't ship migrations inside its
# package. Relocating its migration history into a repo-owned package lets us add
# the django-modeltranslation columns for WebdavServer.menu_title (menu_title_de /
# menu_title_fr) via a committed migration that the hosting Redeploy ("Runs migrate")
# applies automatically. The 0001/0002 files here are verbatim copies of the
# add-on's own initial migrations so the migration graph stays intact.
MIGRATION_MODULES = {
    'juntagrico_webdav': 'potagerpartage.webdav_migrations',
}

ROOT_URLCONF = 'potagerpartage.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.contrib.auth.context_processors.auth',
                'django.template.context_processors.debug',
                'django.template.context_processors.i18n',
                'django.template.context_processors.media',
                'django.template.context_processors.static',
                'django.template.context_processors.tz',
                'django.template.context_processors.request',
                'django.contrib.messages.context_processors.messages',
                'juntagrico.context_processors.vocabulary',
            ],
        },
    },
]

WSGI_APPLICATION = 'potagerpartage.wsgi.application'

# HTTP

MIDDLEWARE = [
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.locale.LocaleMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'juntagrico_translations.middleware.MemberLanguagePreferenceMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'impersonate.middleware.ImpersonateMiddleware',
    'django.contrib.sites.middleware.CurrentSiteMiddleware'
]

# Database
# https://docs.djangoproject.com/en/4.2/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': os.environ.get('JUNTAGRICO_DATABASE_ENGINE','django.db.backends.sqlite3'), 
        'NAME': os.environ.get('JUNTAGRICO_DATABASE_NAME','potagerpartage.db'), 
        'USER': os.environ.get('JUNTAGRICO_DATABASE_USER'),
        'PASSWORD': os.environ.get('JUNTAGRICO_DATABASE_PASSWORD'),
        'HOST': os.environ.get('JUNTAGRICO_DATABASE_HOST', 'localhost'),
        'PORT': os.environ.get('JUNTAGRICO_DATABASE_PORT', False),
    }
}

# Email

EMAIL_BACKEND='juntagrico.backends.email.EmailBackend'

EMAIL_HOST = os.environ.get('JUNTAGRICO_EMAIL_HOST')
EMAIL_HOST_USER = os.environ.get('JUNTAGRICO_EMAIL_USER')
EMAIL_HOST_PASSWORD = os.environ.get('JUNTAGRICO_EMAIL_PASSWORD')
EMAIL_PORT = int(os.environ.get('JUNTAGRICO_EMAIL_PORT', '25'))
EMAIL_USE_TLS = os.environ.get('JUNTAGRICO_EMAIL_TLS', 'False')=='True'
EMAIL_USE_SSL = os.environ.get('JUNTAGRICO_EMAIL_SSL', 'False')=='True'

# Internationalization
# https://docs.djangoproject.com/en/4.2/topics/i18n/

USE_I18N = True
USE_L10N = True
LANGUAGE_CODE = 'de'
LANGUAGES = [
    ('de', _('Deutsch')),
    ('fr', _('Französisch')),
]
DATE_INPUT_FORMATS =['%d.%m.%Y']

TIME_ZONE = 'Europe/Zurich'
USE_TZ = True

# Static files (CSS, JavaScript, Images)
# django.contrib.staticfiles
# https://docs.djangoproject.com/en/4.2/howto/static-files/

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'static'

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage",
    },
}

# django.contrib.sites Settings

SITE_ID = 1


# django.contrib.auth Settings

AUTHENTICATION_BACKENDS = (
    'juntagrico.util.auth.AuthenticateWithEmail',
    'django.contrib.auth.backends.ModelBackend'
)

LOGIN_REDIRECT_URL = "/"


# impersonate Settings

IMPERSONATE = {
    'REDIRECT_URL': '/my/profile',
}


# crispy_form Settings

CRISPY_TEMPLATE_PACK = 'bootstrap4'


# import_export Settings

IMPORT_EXPORT_EXPORT_PERMISSION_CODE = 'view'


# Rich text editor settings

DJRICHTEXTFIELD_CONFIG = defaults.richtextfield_config(LANGUAGE_CODE)


# juntagrico Settings

VOCABULARY = {
    'de': defaults.german(
        subscription=('Ernteanteil', 'Ernteanteile', 'm'),
        co_member=('Co-Mitglied', 'Co-Mitglieder', 'n'),
        depot=('Abholort', 'Abholorte', 'm'),
        package='Erntekorb',
    ),
    'fr': defaults.french(
        subscription=('part de récolte', 'parts de récolte', 'f'),
        co_member=('co-membre', 'co-membres', 'm'),
        depot=('lieu de récupération', 'lieux de récupération', 'm'),
        package='panier de récolte',
    ),
}

ORGANISATION_NAME = "potager partagé - Spärs divers"
ORGANISATION_LONG_NAME = "Potager Partagé - Spärs divers"
ORGANISATION_ADDRESS = {
    "name":"potager partagé - Spärs divers",
    "street" : "Richard-La-Nicca-Weg",
    "number" : "11",
    "zip" : "2503",
    "city" : "Biel/Bienne",
    "extra" : "c/o Schulthess/Lasowsky"
}
ORGANISATION_BANK_CONNECTION = {
    "PC" : "-",
    "IBAN" : "-",
    "BIC" : "-",
    "NAME" : "-",
    "ESR" : ""
}
ORGANISATION_WEBSITE = {
    'name': "www.potager-partage.ch",
    'url': "https://www.potager-partage.ch"
}

BYLAWS = _('https://spaers-divers.ch/wp-content/uploads/2026/03/Spaers-divers-potager-partage-HRweb-260123-de.pdf')

CONTACTS = {
    "general": "info@potager-partage.ch"
}

REQUIRE_SUBSCRIPTION = True

ENABLE_SHARES = True
SHARE_PRICE = "300"

STYLES = {'static': [
    'potagerpartage/css/customize.css',
    'juntagrico_translations/css/style.css',
]}

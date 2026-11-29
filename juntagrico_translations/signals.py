from django.dispatch import receiver
from django.utils.translation import activate

from juntagrico.mailer import EmailBuilder
from juntagrico.signals import pre_render

from .models import MemberLanguagePreference


@receiver(pre_render, sender=EmailBuilder)
def set_member_email_language(sender, recipient, **kwargs):
    if recipient is None:
        return

    try:
        language = recipient.language_preference.language
    except MemberLanguagePreference.DoesNotExist:
        return

    activate(language)
from django.conf import settings
from django.views.i18n import set_language as django_set_language

from juntagrico.entity.member import Member

from .models import MemberLanguagePreference


def set_language(request):
    response = django_set_language(request)
    language = request.POST.get('language')
    if request.user.is_authenticated and language in dict(settings.LANGUAGES):
        member = Member.objects.filter(user=request.user).first()
        if member is not None:
            MemberLanguagePreference.objects.update_or_create(
                member=member,
                defaults={'language': language},
            )
    return response
from django.utils import translation

from juntagrico.entity.member import Member

from .models import MemberLanguagePreference


class MemberLanguagePreferenceMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            member = Member.objects.filter(user=request.user).first()
            if member is not None:
                preference, _ = MemberLanguagePreference.objects.get_or_create(
                    member=member,
                    defaults={'language': request.LANGUAGE_CODE},
                )
                translation.activate(preference.language)
                request.LANGUAGE_CODE = preference.language

        return self.get_response(request)
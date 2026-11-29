from django.contrib.auth.models import User
from django.http import HttpResponse
from django.test import RequestFactory
from django.urls import reverse
from django.utils import translation
from juntagrico.mailer import EmailBuilder
from juntagrico.tests import JuntagricoTestCase

from .middleware import MemberLanguagePreferenceMiddleware
from .models import MemberLanguagePreference
from .signals import set_member_email_language


class MemberLanguageTestCase(JuntagricoTestCase):
    fixtures = []

    @classmethod
    def setUpTestData(cls):
        user = User.objects.create_user(username='language_member', password='test')
        cls.member = cls.create_member('language@example.org', user=user)


class LanguageSelectionTests(MemberLanguageTestCase):
    def test_selected_language_is_saved_for_authenticated_member(self):
        self.client.force_login(self.member.user)

        response = self.client.post(reverse('set_language'), {'language': 'fr', 'next': '/'})

        self.assertEqual(response.status_code, 302)
        preference = MemberLanguagePreference.objects.get(member=self.member)
        self.assertEqual(preference.language, 'fr')


class MemberLanguagePreferenceMiddlewareTests(MemberLanguageTestCase):
    def test_saves_resolved_language_for_member_without_preference(self):
        request = RequestFactory().get('/')
        request.user = self.member.user
        request.LANGUAGE_CODE = 'fr'
        response = HttpResponse()

        def get_response(request):
            self.assertEqual(translation.get_language(), 'fr')
            return response

        middleware = MemberLanguagePreferenceMiddleware(get_response)

        with translation.override('de'):
            self.assertIs(middleware(request), response)

        preference = MemberLanguagePreference.objects.get(member=self.member)
        self.assertEqual(preference.language, 'fr')
        self.assertEqual(request.LANGUAGE_CODE, 'fr')

    def test_uses_existing_preference_without_overwriting_it(self):
        MemberLanguagePreference.objects.create(member=self.member, language='fr')
        request = RequestFactory().get('/')
        request.user = self.member.user
        request.LANGUAGE_CODE = 'de'
        response = HttpResponse()

        def get_response(request):
            self.assertEqual(translation.get_language(), 'fr')
            return response

        middleware = MemberLanguagePreferenceMiddleware(get_response)

        with translation.override('de'):
            self.assertIs(middleware(request), response)

        self.assertEqual(MemberLanguagePreference.objects.get(member=self.member).language, 'fr')
        self.assertEqual(request.LANGUAGE_CODE, 'fr')


class MemberEmailLanguageTests(MemberLanguageTestCase):
    def test_pre_render_activates_the_recipient_language(self):
        MemberLanguagePreference.objects.create(member=self.member, language='fr')

        with translation.override('de'):
            set_member_email_language(EmailBuilder, recipient=self.member)
            self.assertEqual(translation.get_language(), 'fr')
from django.db import models


class MemberLanguagePreference(models.Model):
    member = models.OneToOneField(
        'juntagrico.Member', on_delete=models.CASCADE, related_name='language_preference'
    )
    language = models.CharField(max_length=10)
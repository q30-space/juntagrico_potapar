from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('juntagrico', '0063_invitee'),
    ]

    operations = [
        migrations.CreateModel(
            name='MemberLanguagePreference',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('language', models.CharField(max_length=10)),
                ('member', models.OneToOneField(
                    on_delete=models.CASCADE,
                    related_name='language_preference',
                    to='juntagrico.member',
                )),
            ],
        ),
    ]
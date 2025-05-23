from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Policy',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('plcyNo', models.CharField(max_length=255)),
                ('plcyNm', models.CharField(max_length=255)),
                ('plcyKywdNm', models.CharField(max_length=255)),
                ('plcyExplnCn', models.TextField()),
                ('plcySprtCn', models.TextField()),
                ('aplyYmD', models.CharField(max_length=255)),
                ('schoolCd', models.CharField(max_length=100)),
                ('jobCd', models.CharField(max_length=100)),
                ('mrgSttsCd', models.CharField(max_length=100)),
                ('zipCd', models.TextField()),
            ],
        ),
        migrations.CreateModel(
            name='PolicyScrap',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('policy', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='policies.policy')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
        ),
    ]

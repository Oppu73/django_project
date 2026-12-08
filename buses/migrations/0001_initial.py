from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Bus",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("bus_number", models.CharField(max_length=30)),
                ("route", models.CharField(max_length=150)),
                ("driver_name", models.CharField(max_length=100)),
                ("capacity", models.CharField(max_length=20)),
            ],
        ),
    ]

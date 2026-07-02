from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Ticket",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=150)),
                ("description", models.TextField()),
                ("requester_name", models.CharField(max_length=100)),
                ("requester_email", models.EmailField(blank=True, max_length=254)),
                ("category", models.CharField(choices=[("Hardware", "Hardware"), ("Software", "Software"), ("Network", "Network"), ("Account Access", "Account Access"), ("Security", "Security"), ("Other", "Other")], default="Other", max_length=50)),
                ("priority", models.CharField(choices=[("Low", "Low"), ("Medium", "Medium"), ("High", "High"), ("Critical", "Critical")], default="Medium", max_length=20)),
                ("status", models.CharField(choices=[("Open", "Open"), ("In Progress", "In Progress"), ("Resolved", "Resolved"), ("Closed", "Closed")], default="Open", max_length=20)),
                ("assignee", models.CharField(blank=True, max_length=100)),
                ("resolution_notes", models.TextField(blank=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("resolved_at", models.DateTimeField(blank=True, null=True)),
            ],
            options={"ordering": ["-created_at"]},
        ),
    ]

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

	dependencies = [
		("ccrp", "0002_email_addresses"),
	]

	operations = [
		migrations.CreateModel(
			name="Note",
			fields=[
				("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
				("note_txt", models.CharField(max_length=255)),
				(
					"person",
					models.ForeignKey(
						on_delete=django.db.models.deletion.CASCADE,
						related_name="notes",
						to="ccrp.person",
					),
				),
			],
			options={"ordering": ["person__last_name", "person__first_name", "id"]},
		),
	]

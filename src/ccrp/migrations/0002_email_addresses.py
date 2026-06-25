from django.db import migrations, models
import django.db.models.deletion


def backfill_emails(apps, schema_editor):
	Person = apps.get_model("ccrp", "Person")
	Email = apps.get_model("ccrp", "Email")

	person_field_names = {field.name for field in Person._meta.local_fields}
	if "email" not in person_field_names:
		return

	for person in Person.objects.exclude(email="").iterator():
		Email.objects.get_or_create(
			person_id=person.id,
			email=person.email,
			defaults={"preferred": True},
		)


class Migration(migrations.Migration):

	dependencies = [
		("ccrp", "0001_initial"),
	]

	operations = [
		migrations.CreateModel(
			name="Email",
			fields=[
				("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
				("email", models.EmailField(max_length=254)),
				("preferred", models.BooleanField(default=False)),
				(
					"person",
					models.ForeignKey(
						on_delete=django.db.models.deletion.CASCADE,
						related_name="emails",
						to="ccrp.person",
					),
				),
			],
			options={"ordering": ["person__last_name", "person__first_name", "id"]},
		),
		migrations.AddConstraint(
			model_name="email",
			constraint=models.UniqueConstraint(fields=("person", "email"), name="unique_email_per_person"),
		),
		migrations.RunPython(backfill_emails, migrations.RunPython.noop),
		migrations.RemoveField(
			model_name="person",
			name="email",
		),
	]
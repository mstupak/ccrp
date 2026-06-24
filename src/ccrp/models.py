from django.db import models


class PersonStatus:
	PROVISIONAL = 'PROVISIONAL'
	ACTIVE = 'ACTIVE'
	INACTIVE = 'INACTIVE'
	CHOICES = [
		(PROVISIONAL, 'Provisional'),
		(ACTIVE, 'Active'),
		(INACTIVE, 'Inactive'),
	]


class PersonProject:
	VDB = 'VDB'
	PCO = 'PCO'
	CHOICES = [
		(VDB, 'VDB'),
		(PCO, 'PCO'),
	]


class PersonBase(models.Model):
	"""Shared identity/contact schema used by VDB and PCO people records."""

	first_name = models.CharField(max_length=100)
	last_name = models.CharField(max_length=100)
	email = models.EmailField(unique=True)
	voterid = models.CharField(max_length=50, blank=True, default="", editable=False)
	status = models.CharField(
		max_length=20,
		choices=PersonStatus.CHOICES,
		default=PersonStatus.PROVISIONAL,
	)
	project = models.CharField(
		max_length=10,
		choices=PersonProject.CHOICES,
		default=PersonProject.VDB,
	)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		abstract = True
		ordering = ['last_name', 'first_name']

	def __str__(self):
		return self.full_name

	@property
	def full_name(self):
		return f"{self.first_name} {self.last_name}".strip()

	@property
	def event_management_name(self):
		if self.status == PersonStatus.PROVISIONAL:
			return f"{self.full_name}:Provisional"
		return self.full_name


class AddressType:
	HOME = 'HOME'
	MAILING = 'MAILING'
	CHOICES = [
		(HOME, 'Home'),
		(MAILING, 'Mailing'),
	]


class AddressBase(models.Model):
	"""Shared address fields; concrete apps provide the person relation."""

	address_type = models.CharField(max_length=10, choices=AddressType.CHOICES)
	street = models.CharField(max_length=255)
	city = models.CharField(max_length=100)
	state = models.CharField(max_length=100)
	zip_code = models.CharField(max_length=20)

	class Meta:
		abstract = True
		ordering = ['address_type']


class PhoneType:
	CELL = 'CELL'
	WORK = 'WORK'
	HOME = 'HOME'
	CHOICES = [
		(CELL, 'Cell'),
		(WORK, 'Work'),
		(HOME, 'Home'),
	]


class PhoneNumberBase(models.Model):
	"""Shared phone fields; concrete apps provide the person relation and save behavior."""

	phone_type = models.CharField(max_length=10, choices=PhoneType.CHOICES)
	number = models.CharField(max_length=20)
	preferred = models.BooleanField(default=False)

	class Meta:
		abstract = True
		ordering = ['phone_type', 'id']

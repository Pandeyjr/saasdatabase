from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=255, unique=True)
    contact_email = models.EmailField()
    database_name = models.CharField(max_length=255, unique=True)
    db_user = models.CharField(max_length=255, default='postgres')
    db_password = models.CharField(max_length=255, default='kreatech')
    db_host = models.CharField(max_length=255, default='localhost')
    db_port = models.CharField(max_length=10, default='5432')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

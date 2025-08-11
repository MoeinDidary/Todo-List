from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.

class User(AbstractUser):
    avatar = models.ImageField(verbose_name='avatar', upload_to='uploads/images', null=True, blank=True)
    email_active_code = models.CharField(verbose_name="email active code", max_length=100)
    address = models.TextField(verbose_name="address", null=True, blank=True)
    about_user = models.TextField(verbose_name="about user", null=True, blank=True)

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    def __str__(self):
        if self.first_name is not '' and self.last_name is not '':
            return self.username
        return self.email

from django.db import models

from account_module.models import User


# Create your models here.

class Task(models.Model):
    user = models.ForeignKey(User,verbose_name='User', on_delete=models.CASCADE)
    title = models.CharField(verbose_name='Title', max_length=300)
    description = models.TextField(verbose_name='Description', null=True, blank=True)
    completed = models.BooleanField(verbose_name='Completed', default=False)

    class Meta:
        verbose_name = 'Task'
        verbose_name_plural = 'Tasks'

    def __str__(self):
        return self.title

# coding:utf-8

from django.db import models

from .model import BaseModel


class users(BaseModel):
    # id=models.BigIntegerField(verbose_name="Auto-increment ID")
    username = models.CharField(max_length=100, verbose_name='Account')
    password = models.CharField(max_length=100, verbose_name='Password')
    role = models.CharField(max_length=100, verbose_name='Role')
    addtime = models.DateTimeField(auto_now_add=False, verbose_name='Creation Time')
    image = models.CharField(max_length=100, verbose_name='Avatar')

    __tablename__ = 'users'

    class Meta:
        db_table = 'users'
        verbose_name = verbose_name_plural = 'Admin Table'

    # def __str__(self):
    #     return self.username

# coding:utf-8

from django.db import models

from .model import BaseModel


class config(BaseModel):
    # id=models.BigIntegerField(verbose_name="Auto-increment ID")
    name = models.CharField(max_length=100, verbose_name='Key Name')
    value = models.CharField(max_length=100, verbose_name='Key Value')
    url = models.CharField(max_length=100, verbose_name='Key Value')

    __tablename__ = 'config'

    class Meta:
        db_table = 'config'
        verbose_name = verbose_name_plural = 'Configuration Table'

    # def __str__(self):
    #     return self.name

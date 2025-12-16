from django.db import models

class Book(models.Model):
    bno  = models.IntegerField()
    bname = models.CharField(max_length=64)
    byear = models.IntegerField()
    bprice = models.IntegerField()
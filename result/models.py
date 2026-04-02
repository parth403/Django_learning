from datetime import date
from django.db import models

# Create your models here.

class Musician(models.Model):
    first_name=models.CharField(max_length=50)
    last_name=models.CharField(max_length=50)
    instruments=models.CharField(max_length=100)

class Album(models.Model):
        artist=models.ForeignKey(Musician,on_delete=models.CASCADE)
        name=models.CharField(max_length=50)
        release_date=models.DateField()
        num_stars=models.IntegerField()

class Person(models.Model):
      name=models.CharField(max_length=50)

      def __str__(self):
        return self.name
      
class MusicGroup(models.Model):
    name=models.CharField(max_length=50)
    members=models.ManyToManyField(Person,through='Membership')

    def __str__(self):
        return self.name

class Membership(models.Model):
    person=models.ForeignKey(Person,on_delete=models.CASCADE)
    group=models.ForeignKey(MusicGroup,on_delete=models.CASCADE)
    date_joined=models.DateField()
    invite_reason=models.CharField(max_length=50)

    class Meta:
         constraints=[
              models.UniqueConstraint(
                   fields=['person','group'],name="unique_person_group"
              )
         ]


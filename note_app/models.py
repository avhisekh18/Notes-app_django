from django.db import models

#yo class banaunu ko matlab database ma table banaunu nai ho
class Note(models.Model):
    task = models.CharField(max_length=200)
    is_completed = models.BooleanField(default=False)
    
def __str__(self):
    return self.task


from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True


class MoodHistory(TimeStampedModel):
    user_text = models.CharField(max_length=200)
    mood = models.CharField(max_length=20)
    song = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.mood} - {self.created_at}"

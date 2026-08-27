from django.db import models


class SignalTest(models.Model):
    name = models.CharField(max_length=100)


class SignalResult(models.Model):
    test = models.OneToOneField(
        SignalTest,
        on_delete=models.CASCADE
    )
    thread_id = models.CharField(max_length=100)
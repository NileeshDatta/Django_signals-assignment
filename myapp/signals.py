import threading
import time

from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import SignalTest, SignalResult


@receiver(post_save, sender=SignalTest)
def signal_receiver(sender, instance, created, **kwargs):

    if created:

        # Used for Question 1
        time.sleep(2)

        # Used for Question 2
        SignalResult.objects.create(
            test=instance,
            thread_id=str(threading.get_ident())
        )
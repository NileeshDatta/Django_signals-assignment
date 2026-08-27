import time
import threading

from django.db import transaction
from django.test import TestCase

from .models import SignalTest, SignalResult


class DjangoSignalTests(TestCase):

    def test_signals_are_synchronous(self):
        print("\nQ1: Are Django signals synchronous or asynchronous?")
        start = time.perf_counter()
        SignalTest.objects.create(name="Sync Test")

        duration = time.perf_counter() - start
        print(f"\nExecution time: {duration:.2f} seconds")
        self.assertGreaterEqual(duration, 2)
        

    def test_signals_run_in_same_thread(self):
        print("\nQ2: Do Django signals run in the same thread as the caller?")
        caller_thread = threading.get_ident()
        test = SignalTest.objects.create(name="Thread Test")
        result = SignalResult.objects.get(test=test)
        signal_thread = int(result.thread_id)

        print(f"\nCaller thread: {caller_thread}")
        print(f"Signal thread: {signal_thread}")

        self.assertEqual(caller_thread,signal_thread)
        

    def test_signal_uses_active_transaction(self):
        print("\nQ3: Do Django signals run in the same database transaction as the caller?")
        test_id = None

        try:
            with transaction.atomic():
                test = SignalTest.objects.create(name="Transaction Test")
                test_id = test.id
                self.assertTrue(SignalResult.objects.filter(test_id=test_id).exists())
                raise Exception("Rollback transaction")
            

        except Exception:
            pass

        test_exists = SignalTest.objects.filter(id=test_id).exists()

        result_exists = SignalResult.objects.filter(test_id=test_id).exists()

        print(f"\nTest exists after rollback: {test_exists}")
        print(f"Signal result exists after rollback: {result_exists}")

        self.assertFalse(test_exists)
        self.assertFalse(result_exists)
        
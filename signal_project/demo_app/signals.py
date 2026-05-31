import time
import threading
from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from django.db import transaction
from .models import DemoModel

# ==================== QUESTION 1: SYNCHRONOUS EXECUTION ====================
@receiver(pre_save, sender=DemoModel)
def slow_sync_receiver(sender, instance, **kwargs):
    """This receiver takes 5 seconds to complete, blocking the caller"""
    print(f"[SYNC TEST] Signal receiver: Starting slow operation for '{instance.name}'...")
    time.sleep(5)  # Simulate long-running task
    print(f"[SYNC TEST] Signal receiver: Finished slow operation for '{instance.name}'")
    return "Receiver completed"

# ==================== QUESTION 2: SAME THREAD ====================
@receiver(post_save, sender=DemoModel)
def thread_check_receiver(sender, instance, created, **kwargs):
    """This receiver prints the thread ID"""
    current_thread_id = threading.current_thread().ident
    current_thread_name = threading.current_thread().name
    print(f"[THREAD TEST] Signal receiver - Thread ID: {current_thread_id}, Thread Name: {current_thread_name}")

# ==================== QUESTION 3: SAME TRANSACTION ====================
@receiver(post_save, sender=DemoModel)
def transaction_rollback_receiver(sender, instance, created, **kwargs):
    """This receiver rolls back the transaction, affecting the caller's save"""
    if created and "rollback_test" in instance.name.lower():
        print(f"[TRANSACTION TEST] Signal receiver: Rolling back transaction for '{instance.name}'!")
        transaction.set_rollback(True)
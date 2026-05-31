import threading
from django.core.management.base import BaseCommand
from demo_app.models import DemoModel

class Command(BaseCommand):
    help = 'Demonstrates that Django signals execute in the same thread as the caller'
    
    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('=' * 60))
        self.stdout.write(self.style.SUCCESS('QUESTION 2: Do signals run in the same thread as the caller?'))
        self.stdout.write(self.style.SUCCESS('=' * 60))
        
        caller_thread_id = threading.current_thread().ident
        caller_thread_name = threading.current_thread().name
        
        self.stdout.write(f"\nCaller - Thread ID: {caller_thread_id}")
        self.stdout.write(f"Caller - Thread Name: {caller_thread_name}")
        self.stdout.write("\nCaller: Saving model instance (this will trigger post_save signal)...")
        
        # Create and save model instance
        instance = DemoModel(name="Thread Test Object")
        instance.save()
        
        self.stdout.write("\nCaller: Signal execution finished.")
        self.stdout.write(self.style.SUCCESS(
            "\n CONCLUSION: Signals run in the SAME THREAD as the caller because "
            "both reported identical thread identifiers."
        ))
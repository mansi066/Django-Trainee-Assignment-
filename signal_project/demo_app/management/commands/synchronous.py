import time
from django.core.management.base import BaseCommand
from demo_app.models import DemoModel

class Command(BaseCommand):
    help = 'Demonstrates that Django signals execute synchronously by default'
    
    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('=' * 60))
        self.stdout.write(self.style.SUCCESS('QUESTION 1: Are Django signals synchronous?'))
        self.stdout.write(self.style.SUCCESS('=' * 60))
        
        self.stdout.write("\nCaller: About to save a model instance...")
        start_time = time.time()
        
        # Create and save a model instance
        instance = DemoModel(name="Sync Test Object")
        instance.save()  
        
        end_time = time.time()
        elapsed = end_time - start_time
        
        self.stdout.write(f"\nCaller: Model save completed!")
        self.stdout.write(f"Time elapsed: {elapsed:.2f} seconds")
        
        if elapsed >= 5:
            self.stdout.write(self.style.SUCCESS(
                f"\nCONCLUSION: Signals are SYNCHRONOUS because the caller waited "
                f"{elapsed:.2f} seconds for the signal receiver to complete."
            ))
        else:
            self.stdout.write(self.style.ERROR(
                f"\nCONCLUSION: Signals appear asynchronous (elapsed: {elapsed:.2f}s)"
            ))
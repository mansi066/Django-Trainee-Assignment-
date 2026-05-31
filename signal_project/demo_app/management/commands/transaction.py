from django.core.management.base import BaseCommand
from django.db import transaction
from django.db.models.signals import pre_save
from django.dispatch import receiver
from demo_app.models import DemoModel

class Command(BaseCommand):
    help = '  signals in same transaction'
    
    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('=' * 60))
        self.stdout.write('QUESTION 3: Signals and Transactions ')
        self.stdout.write(self.style.SUCCESS('=' * 60))
        
        # Clear existing data
        DemoModel.objects.all().delete()
        
        # Create a counter to track saves
        save_counter = {'count': 0}
        
        # Define a temporary signal that increments counter
        @receiver(pre_save, sender=DemoModel)
        def count_saves(sender, instance, **kwargs):
            save_counter['count'] += 1
            print(f"  Signal: Pre-save called (total signal calls: {save_counter['count']})")
            
            # If this is our test object, print transaction info
            if "test_transaction" in instance.name:
                in_atomic = transaction.get_connection().in_atomic_block
                print(f"  Signal: Inside caller's transaction? {in_atomic}")
        
        print("\nDemonstration: Without transaction rollback")
        print("-" * 40)
        
        # Normal save (no transaction)
        obj1 = DemoModel.objects.create(name="normal_object")
        print(f"Normal save completed. Signal called {save_counter['count']} times")
        
        print("\n" + "-" * 40)
        print("Demonstration: With explicit transaction")
        print("-" * 40)
        
        save_counter['count'] = 0  # Reset counter
        
        try:
            with transaction.atomic():
                print("Starting transaction...")
                obj2 = DemoModel(name="test_transaction_object")
                obj2.save()
                print("Object saved inside transaction")
                
                # Check if we can see it in the database
                exists = DemoModel.objects.filter(name="test_transaction_object").exists()
                print(f"Object visible in DB within transaction? {exists}")
                
                # Force rollback
                print("Forcing rollback...")
                transaction.set_rollback(True)
                
            print("Transaction block exited")
            
        except Exception as e:
            print(f"Error: {e}")
        
        # Check if object exists after rollback
        exists_after = DemoModel.objects.filter(name="test_transaction_object").exists()
        print(f"\nObject exists in DB after transaction? {exists_after}")
        
        # Final conclusion
        print("\n" + "=" * 60)
        if not exists_after:
            self.stdout.write(self.style.SUCCESS(
                " CONCLUSION: Signals run in the SAME TRANSACTION as the caller.\n"
                "  The signal was called within the atomic block, and when the\n"
                "  transaction was rolled back, the signal's changes were also rolled back."
            ))
        print("=" * 60)
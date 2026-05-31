from django.core.management import call_command
from django.core.management.base import BaseCommand

class Command(BaseCommand):
    help = 'Runs all signal demonstration tests'
    
    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('\n' + '='*80))
        self.stdout.write(self.style.SUCCESS('RUNNING ALL SIGNAL DEMONSTRATION TESTS'))
        self.stdout.write(self.style.SUCCESS('='*80 + '\n'))
        
        commands = ['synchronous', 'thread', 'transaction']
        
        for cmd in commands:
            call_command(cmd)
            self.stdout.write('\n' + '-'*80 + '\n')
        
        self.stdout.write(self.style.SUCCESS('\n✓ All tests completed!\n'))
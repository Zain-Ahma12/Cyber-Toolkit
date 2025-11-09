import time
import itertools
import sys

def animate_loading(duration_seconds):
    spinner = itertools.cycle(['S', 'SE', 'SEC','SECU','SECUR','SECURE'])
    start_time = time.time()
    while time.time() - start_time < duration_seconds:
        sys.stdout.write(f'\rLoading {next(spinner)} ')
        sys.stdout.flush()
        time.sleep(0.18) # Controls the speed of the animation
    clear_length = len('Loading ') + max(len(s) for s in ['S', 'SE', 'SEC','SECU','SECUR','SECURE'])
    sys.stdout.write('\rDone!' + ' ' * (clear_length - len('Done!')) + '\n') # Clear the line and add "Done!"

print("Starting a simulated long process...")
animate_loading(1) # Animate for 3 seconds
print("Process completed.")
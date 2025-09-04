import time
from datetime import datetime

while True:
    current_time = datetime.now().strftime("%H:%M:%S")  # 24-hour format
    print("\rCurrent Time:", current_time, end="")  # overwrite on same line
    time.sleep(1)  # wait for 1 second

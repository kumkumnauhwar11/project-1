
from datetime import datetime
import time

class clock:

    def show_24_hours(self):
        print("This is the time according to the 24 hours clock.")
        return datetime.now().strftime("%H:%M:%S")

    def show_12_hours(self):
        print("This is the time according to the 12 hours clock.")
        return datetime.now().strftime("%I:%M:%S %p")

    def show_date_time(self):
        print("This is today's date and time.")
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def run(self):
        mode = int(input("Enter modes: \n1: 24hrs clock\n2: 12 hrs clock\n3: date and time\n"))
        if mode == 1:
            print(self.show_24_hours())
        elif mode == 2:
            print(self.show_12_hours())
        elif mode == 3:
            print(self.show_date_time())
        else:
            print("Invalid Mode!")


class stopwatch:

    def __init__(self):
        self.start_time = None
        self.running = False
        self.elapsed_time = 0

    def start(self):
        if not self.running:
            self.start_time = time.time()
            self.running = True
            print("Stopwatch started...")

    def stop(self):
        if self.running:
            elapsed = time.time() - self.start_time
            self.elapsed_time += elapsed
            self.running = False
            print("Stopped at:", elapsed)
            return elapsed

    def reset(self):
        self.start_time = None
        self.elapsed_time = 0
        self.running = False
        print("Reset done.")

    def get_time(self):
        if self.running:
            return self.elapsed_time + (time.time() - self.start_time)
        print("The elapsed time is:", self.elapsed_time)


class countdown:

    def __init__(self, duration):
        self.duration = duration
        self.remaining_time = duration
        self.running = False

    def start(self):
        if self.running:
            print("Countdown is already running")
            return

        self.running = True
        print("Countdown started...")

        while self.remaining_time > 0 and self.running:
            print("Time left:", self.remaining_time)
            time.sleep(1)
            self.remaining_time -= 1

        if self.remaining_time == 0:
            self.running = False
            print("Countdown finished!")

    def pause(self):
        if self.running:
            self.running = False
            print("Countdown paused at:", self.remaining_time)

    def resume(self):
        if not self.running:
            self.running = True
            print("Resuming countdown...")
            self.start()

    def reset(self):
        self.remaining_time = self.duration
        self.running = False
        print("Countdown reset to:", self.duration)

    def get_remaining_time(self):
        return self.remaining_time

    def is_finished(self):
        return self.remaining_time == 0


class alarm:

    def __init__(self, alarm_time=None):
        self.alarm_time = alarm_time
        self.snooze_time = [5, 10, 15, 30]
        self.ringing = False
        self.is_set = False

    def set_alarm(self):
        self.alarm_time = input("Set the alarm time (HH:MM:SS): ")
        self.is_set = True
        print("The alarm at", self.alarm_time, "has been set.")

    def check_alarm(self):
        if self.is_set:
            print("Alarm is set for", self.alarm_time)
        else:
            print("Alarm hasn't been set.")

    def stop_alarm(self):
        if self.ringing:
            self.ringing = False
            print("Alarm has stopped...")

    def snooze_alarm(self):
        if self.alarm_time and self.ringing:
            print("Alarm snoozed for", self.snooze_time[0], "minutes")

    def reset_alarm(self):
        self.alarm_time = None
        self.is_set = False
        self.ringing = False
        print("Alarm reset...")


class clockApp:

    def __init__(self):
        self.clock = clock()
        self.alarm = alarm()
        self.stopwatch = stopwatch()
        self.countdown = countdown(10)
        self.running = True

    def show_menu(self):
        print("\n----- Clock Application Menu -----")
        print("1 : Clock")
        print("2 : Stopwatch")
        print("3 : Countdown")
        print("4 : Alarm")
        print("5 : Exit")

    def make_choice(self, choice):
        if choice == 1:
            self.clock.run()
        elif choice == 2:
            self.stopwatch.start()
            time.sleep(2)
            self.stopwatch.stop()
            self.stopwatch.get_time()
        elif choice == 3:
            self.countdown.start()
        elif choice == 4:
            self.alarm.set_alarm()
            self.alarm.check_alarm()
        elif choice == 5:
            print("Exiting program... Goodbye!")
            self.running = False
        else:
            print("Wrong choice!!")

    def run(self):
        while self.running:
            self.show_menu()
            try:
                choice = int(input("Enter your choice: "))
                self.make_choice(choice)
            except ValueError:
                print("Invalid input, please enter a number.")


the_final_call = clockApp()
the_final_call.run()

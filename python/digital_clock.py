from datetime import datetime
import sys
import time

class clock:

    def __init__(self):
      pass

    def show_24_hours(self):
     print(" This is the time according to the 24 hours clock.")
     return datetime.now().strftime("%H:%M:%S")

    def show_12_hours(self):
     print(" This is the time according to the 12 hours clock.")
     return datetime.now().strftime("%I:%M:%S %p")

    def show_date_time(self):
        print("This is today's date and time.")
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def run(self):
        mode = int(input(" Enter modes: \n1: 24hrs clock\n2: 12 hrs clock\n3: date and time\n"))
        try:
            if mode == 1:
                print(self.show_24_hours())

            if mode == 2:
                print(self.show_12_hours())

            if mode == 3:
                print(self.show_date_time())

            if mode > 3:
                print("Invalid Mode!")   

            time.sleep(1)     
        except KeyboardInterrupt:
            print(" \nClock stopped.")   

class stopwatch:

    def __init__(self):
        self.start_time = None
        self.running = False
        self.elapsed_time = 0
        
    def start(self):

        if not self.running:
            self.start_time = time.time()  # recording the current time.
            self.running = True
            print(" stopwatch started..." )

    def stop(self):
        
        if self.running:
            elapsed = time.time() - self.start_time # calculate time difference 
            self.elapsed_time += elapsed
            self.running = False
            print("Stopped at: ", elapsed)
            return elapsed
        
    def reset(self):
        self.start_time = None
        self.elapsed_time = 0
        self.running = False
        print("Reset done.")

    def get_time(self):   
        if self.running == True:
            return self.elapsed_time + (time.time() - self.start_time)
         
        print("The elapsed time is: ", self.elapsed_time)
    
class countdown:

    def __init__(self, duration):
        self.duration = duration
        self.remaining_time = duration
        self.running = False

    def start(self):
        if self.running:
            print("countdown is already running")
            return
        
        self.running = True
        print("countdowm started...")

        while self.remaining_time > 0 and self.running:
            print("Time left:", self.remaining_time)
            time.sleep(1)
            self.remaining_time -= 1
        
        if self.remaining_time == 0:
            self.running = False
            return 
        
    def pause(self):
        if self.running:
            self.running = False
            print("Countdown paused at:",self.remaining_time)

    def resume(self):
        if not self.running == True:
            self.running = True
            print("Resuming countdown...")
            self.start()

    def reset(self):
        self.remaining_time = self.duration
        self.running = False
        print("Countdown reset to: ",self.duration)

    def get_remaining_time(self):
        return self.remaining_time

    def is_finished(self):
        return self.remaining_time == 0 
    
class alarm:

    def __init__(self,alarm_time = None):
        self.alarm_time = alarm_time
        self.snooze_time = [5,10,15,30]
        self.ringing = False
        self.is_set = False

    def set_alarm(self):
        set_alarm_time = input("Set the alarm time (HH:MM:SS): ")
        self.is_set = True
        print("The alarm of time",set_alarm_time," has been set.")

    def check_alarm(self):

        if self.is_set == True:
            print("Alarm has set correctly.")
        else:
            print("Alarm hasn't set.")    

    def stop_alarm(self):

        if self.stop_alarm:
         self.ringing = False
         print("Alarm has stopped...")

    def snooze_alarm(self):

        if self.alarm_time:
            if self.ringing:
                print("Alarm will ring again after",self.snooze_time[5]) 

    def reset_alarm(self):
     self.alarm_time = None
     self.is_set = False
     self.ringing = False
     print("Alarm reset..,")  

class clockApp:

    def __init__(self):
        self.clock = clock()
        self.alarm = alarm()
        self.stopwatch = stopwatch()
        self.countdown = countdown(20)
        self.running = True

    def show_menu(self):
        menu = ["clock","alarm","stopwatch","countdown"]
        for item in menu:
            print(item)

    def make_choice(self):
        print(" 1 : Clock\n 2 : Stopwatch\n3 : Countdown\n4 : Alarm. ")
        choice = int(input("Enter the choice: "))

        if choice == 1:
            return self.clock.run()
        elif choice == 2:
            return self.stopwatch.get_time()
        elif choice == 3:
            return self.countdown.start()
        elif choice == 4:
            return self.alarm.set_alarm()
        else:
            print("Wrong choice!!")

    def run(self):
         while self.running :
            choice = int(input("Enter the choice: "))
            self.make_choice(choice)

# the_alarm = alarm()
# the_alarm.set_alarm()
# the_alarm.check_alarm()
# # the_alarm.snooze_alarm()
# the_alarm.stop_alarm()
# the_alarm.reset_alarm()

# the_time = clock()
# the_time.show_12_hours()
# the_time.show_24_hours()
# the_time.show_date_time()
# the_time.run()

# the_timer = stopwatch()
# the_timer.start()
# time.sleep(5)
# print(the_timer.get_time())
# time.sleep(2)
# the_timer.stop()
# the_timer.get_time()

# the_count = countdown(10)
# the_count.start()
# # print(the_count.pause())
# the_count.reset()
# # print(the_count.resume())
# print(the_count.get_remaining_time())
# print(the_count.is_finished())

the_final_call = clockApp()
the_final_call.show_menu()
the_final_call.make_choice()
the_final_call.run()
import threading
import time

# Global variables
var = False
button_pressed = False
button_press_time = 0
signal_led_on = False
countdown_started = False

def f():
    global var
    print(var)

class ButtonThread(threading.Thread):
    def __init__(self, threadID, name):
        threading.Thread.__init__(self)
        self.threadID = threadID
        self.name = name

    def run(self):
        global button_pressed, button_press_time
        print('Starting ' + self.name + ' for button detection.')
        while True:
            # Check the state of the Wait button
            if is_button_pressed():
                button_pressed = True
                button_press_time = time.time()
                while is_button_pressed():
                    time.sleep(0.1)
                button_pressed = False
            time.sleep(0.1)

if __name__ == '__main__':
    # Create and start the button detection thread
    button_thread = ButtonThread(1, "Button-Thread")
    button_thread.daemon = True
    button_thread.start()

    # Main thread to control the traffic light state transitions
    while True:
        # State 3 (Red)
        var = True
        f()
        if button_pressed and time.time() - button_press_time >= 0.5:
            if time.time() - button_press_time < 5:
                signal_led_on = True
                countdown_started = False
            else:
                signal_led_on = True
                countdown_started = True
        if countdown_started and time.time() - button_press_time >= 8:
            var = False
            f()
            # Go back to State 1 (Green)
            signal_led_on = False
            countdown_started = False
        time.sleep(1)

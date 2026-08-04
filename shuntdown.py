import RPi.GPIO as GPIO
import time
import os

GPIO.setmode(GPIO.BCM)

GPIO.setup(18, GPIO.IN, pull_up_down=GPIO.PUD_UP)

GPIO.add_event_detect(18, GPIO.FALLING, bouncetime=500)


num = 0

try:
    while True:
        
        if GPIO.event_detected(18):
            print("External power off...")

            
            print("Data saving...")
            os.system('sync')  
            time.sleep(3)      

            
            print("Power off in five seconds...")
            for num in range(5, 0, -1):
                print(f"-------\n...{num}...\n-------")
                time.sleep(1)

            
            os.system('sudo shutdown -h now')
            break

        time.sleep(0.1)  

finally:
    
    GPIO.cleanup()

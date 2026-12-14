# import time 
# from datetime import datetime
# def time_impromtuprepare():
#     print("YOU HAVE 30 Second To Prepare")
#     print()print(f"\rPrepare yourself... {i} seconds remaining", end="")

# def current_datetime():
#     Time=datetime.now()
#     # formatedate=Time.strftime("%Y-%m-%d-%I-%M-%S")
#     formatedate=Time.strftime("%I:%M:%S")

#     print(formatedate)
# time_impromtuprepare()
# current_datetime()
#-----------------------------------------------------------
# import time
# import winsound
# def preparation_time():
#     print()
#     #print("Welcome with Big round of Appaluse👏")
#     print()
#     print("\nPreparation time: 30 seconds")
#     print("+------------------+")
#     print("|      TIMER       |")
#     print("+------------------+")
#     print()
#     t=input("Are you Ready : ").lower()
#     if t=="yes":
#         for i in range(30, -1, -1):
#             print(f"\rTIME REMAINING :{i:02d}",end="",flush=True)
#             time.sleep(1)


#         # Tick sound
#         winsound.Beep(1000, 100)

#         time.sleep(0.9)

#         print("\rTIME REMAINING : 00")

#          # Final sound
#         winsound.Beep(1500, 700)

#         print("\n\nTIME UP!")


import time
import winsound


def preparation_time():
    n=input("Enter Press : ")
    if n=="":
        print("\nPreparation time: 30 seconds")
        print("+------------------+")
        print("|      TIMER       |")
        print("+------------------+")
        print()

        for i in range(30, 0, -1):
            winsound.Beep(1000, 100)

            print(
            f"\rTIME REMAINING : {i:02d}",
            end="",
            flush=True
        )

            time.sleep(0.9)

            print("\rTIME REMAINING : 00", end="", flush=True)


        winsound.Beep(1500, 700)

        print("\n\nTIME UP!")
        


#preparation_time()
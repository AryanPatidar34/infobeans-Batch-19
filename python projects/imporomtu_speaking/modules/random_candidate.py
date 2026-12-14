import random
import time
import pyttsx3
# candidates=[
#     "Aryan Patidar",
#     "Ajay Lodhi",
#     "Aryan Verma",
#     "Digvijay Chouhan",
#     "Ayush Chouhan",
#     "Gopal Sendhav",
#     "Krishna Parmar",
#      "Nayan Date",
#     "Mohit Gole",
#     "Nitin Mandloi",
#     "Prince Panwar",
#     "Sahil Singh Patel",
#     "Shreeram Patidar",
#     "Vinayak Patel",
#     "Mona Solanki",
#     "Priya Choudhary",
#     "Aaradhana Birla",
#     "Abhiraj",
#     "Aman Tiwari",
#     "Ankit Goswami",
#     "Anshita Kaushal",
#     "Anshika",
#     "Muskan Yadav",
#     "Chhavi Jaiswal",
#     "Palak Choudhary",
#     "Jayant Sharma",
#     "Jaswant Singh",
#     "Khushi",
#     "Kapli Patidar",
#     "Kirti Aasatkar",
#     "Komal Vishwakarma",
#     "Mandakini Kushwah",
#     "Mitanshu Porwal",
#     "Pradeep Sanwaraya",
#     "Pratik Patidar",
#     "Chetan Chauhan",
#     "Rishi Chouhan",
#     "Tarun Sen",
#     "Shreya Shrivastav"
# ]


candiadtes=["Aryan","Rishi","pratik","Pradeep","chetan","Tarun","Mohit"]
def ran_candidates(candidates):
   print("""\n
      +-----------------------------------+
      | Searching for Candidate........   |
      +-----------------------------------+""")
   time.sleep(5)
   choose_one=random.choice(candidates)
   print("""\n
      +-----------------------------+
      | WELCOME TO IMPROMTU SPEAKER |
      +-----------------------------+""")
   print()
   print("Welcome with Big round of Appaluse👏")
   print(f"""\n
      **********************
          {choose_one}       
      **********************""")

   print("if candidate Absent...")
   absent=input("Enter Candidate Absent or not(yes.no) ").lower()
   print()
   if absent=="yes":
        print("Choosing New Candidate.........")
        print()
        choose_one=random.choice(candidates)
        print(f"""\n
              **********************
                  {choose_one}       
              **********************""")
   engine=pyttsx3.init()
   engine.say(f"Congratulation {choose_one},you have been selected ")
   time.sleep(8)
   engine.say("Please Welcome with big round of Appaluse")



# ran_candidates(candidates)   
        





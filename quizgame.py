import random
import time
l1=[]
n=int(input("Enter number of questions:"))
for i in range(n):
    d1={}
    d1["Questions"]=input("Enter question"+str(i+1)+" :")
    d1["Answers"]=input("Enter Answer"+str(i+1)+" :")
    d1["Category"]=input("Enter Category:")
    l1.append(d1)

random.shuffle(l1)
user_category=input("Enter category:")
start_time=time.time()
for j in l1:
   
    if j["Category"]== user_category:
        print(j["Questions"])
        user_answer=input("Enter answer:")
        if user_answer==j["Answers"]:
            user_score=user_score+1
        else:
            print("Incorrect answer")
end_time=time.time()
time_taken=end_time-start_time
        
if use_score==10:
    print("Excellent=")
elif userscore>=5 and user_score<10:
    print("Average and good= ")
else:
    print("bad ")
print("time taken:",time_taken)
print("Final score=",user_score)


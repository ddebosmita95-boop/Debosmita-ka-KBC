print("!! WELCOME TO DEBOSMITA KA KBC !!")
print("Questions ka sahi answer dijiye aur 1 point jitiye warna khali haath ke saath ghr jaiye <3 \n")

quest1=["1. What's the most honest alarm clock?",
        "2. Why do group projects exist?",
        "3. What's the scariest notification a student can see?",
        "4. What's the meaning of 'I'll do it later'?",
        "5. What's the fastest way to clean your room?",
        "6. what's the true purpose of Monday?",
        "7. What happens when you finally decide to study?",
        "8. What is the most powerful student skill?",
        "9. When someone says 'I fell asleep', what might it actually mean?",
        "10. What hurts more than a breakup?"]

opts1=[["a. the one that rings once  b. the one you snooze  c. the one that exposes your bad life choices at 6 AM  d. the silent one"],
       ["a. to learn teamwork  b. to share knowledge  c. so one person does everything  d. to test pateince"],
       ["a. low battery  b. 'assignment due tonight'  c. 'exam tomorrow'  d. 'teacher: see me after class'"],
       ["a. after lunch  b. after dinner  c. when someone reminds me  d. probably never"],
       ["a. organize everything  b. vacuum  c. hide everything under the bed  d. close the door"],
       ["a. fresh start  b. productivity  c. reminder that weekend ended  d. coffee appreciation day"],
       ["a. you focus perfectly  b. you get sleepy  c. your phone suddenly becomes interesting  d. everything except studying happens"],
       ["a. intelligence  b. memory  c. last-minute panic studying  d. guessing answers"],
       ["a. they were tired  b. phone battery died  c. they forgot to reply  d. they were texting someone else"],
       ["a. stubbed toe  b. low battery  c. being left on read  d. slow internet"]]

ans1=["a","c","d","d","d","d","c","d","d","b"]
count=0

for i in range(len(quest1)):
    print(quest1[0])
    print(opts1[0])
    a=input("enter answer: ")
    if a==ans1[0]:
        print("CORRECT ANSWER !!")
        count=count+1
        print("points earned: ",count)
    else :
        print("WRONG ANSWER !!")
        count=count-1
        break

    print(quest1[1])
    print(opts1[1])
    b=input("enter answer: ")
    if b==ans1[1]:
        print("CORRECT ANSWER !!")
        count=count+1
        print("points earned: ",count)
    else :
        print("WRONG ANSWER !!")
        count=count-1
        break

    print(quest1[2])
    print(opts1[2])
    c=input("enter answer: ")
    if c==ans1[2]:
        print("CORRECT ANSWER !!")
        count=count+1
        print("points earned: ",count)
    else :
        print("WRONG ANSWER !!")
        count=count-1
        break

    print(quest1[3])
    print(opts1[3])
    d=input("enter answer: ")
    if d==ans1[3]:
        print("CORRECT ANSWER !!")
        count=count+1
        print("points earned: ",count)
    else :
        print("WRONG ANSWER !!")
        count=count-1
        break

    print(quest1[4])
    print(opts1[4])
    e=input("enter answer: ")
    if e==ans1[4]:
        print("CORRECT ANSWER !!")
        count=count+1
        print("points earned: ",count)
    else :
        print("WRONG ANSWER !!")
        count=count-1
        break

    print(quest1[5])
    print(opts1[5])
    f=input("enter answer: ")
    if f==ans1[5]:
        print("CORRECT ANSWER !!")
        count=count+1
        print("points earned: ",count)
    else :
        print("WRONG ANSWER !!")
        count=count-1
        break

    print(quest1[6])
    print(opts1[6])
    g=input("enter answer: ")
    if g==ans1[6]:
        print("CORRECT ANSWER !!")
        count=count+1
        print("points earned: ",count)
    else :
        print("WRONG ANSWER !!")
        count=count-1
        break

    print(quest1[7])
    print(opts1[7])
    h=input("enter answer: ")
    if h==ans1[7]:
        print("CORRECT ANSWER !!")
        count=count+1
        print("points earned: ",count)
    else :
        print("WRONG ANSWER !!")
        count=count-1
        break

    print(quest1[8])
    print(opts1[8])
    i=input("enter answer: ")
    if i==ans1[8]:
        print("CORRECT ANSWER !!")
        count=count+1
        print("points earned: ",count)
    else :
        print("WRONG ANSWER !!")
        count=count-1
        break

    print(quest1[9])
    print(opts1[9])
    j=input("enter answer: ")
    if j==ans1[9]:
        print("CORRECT ANSWER !!")
        count=count+1
        print("points earned: ",count)
    else :
        print("WRONG ANSWER !!")
        count=count-1
        break
    print("CONGRATS, aapka game khatam hogya ab timewaste na krke padhai pe dhyaan de <3 goodnight")
    break
        
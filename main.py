def box1():
    name=input("What is the patient name ? ").capitalize()
    age=input("How old is he/she ? ")
    diagnosis=input("What is the diagnosis of the patient ? ").capitalize()
   
    with open("Patients_file.txt","a") as file:
        file.write(f"Name:{name}\nAge:{age}\nDiagnosis:{diagnosis}\n-------------------\n")

def box2():
     research=input("What is the patient name ? ").capitalize()
     with open("Patients_file.txt","r") as file:
         found=False
         for l in file:
             if research in l:
        #print the name line
                 print(l.strip())
                 print(file.readline().strip())
                 print(file.readline().strip())
                 found=True
                 break
         if not found:
             print("Patient not found")

# Welcoming the person
print("welcom to Patient app ")
#Asking him about the reason for using the apply
The_reason=input("""To enter patient data,press 1
------------------------------------------------
To inquire about patient information,press 2
------------------------------------------------
To view the full file,press 3 

                        """)
#Varifying the user's answer
if The_reason=="1":
    while True:
        
        box1()
        question1=input("Do you want to add a data for another patient ? ").lower()
        if question1!="yes":
            break
    print("Done!Patient data saved. ")
elif The_reason=="2":
    while True:
        
        box2 ()
        question2=input("Do you want to  inquire about  another patient information ?").lower()
        if question2!="yes":
            break

elif The_reason=="3":
    with open("Patients_file.txt","r") as file:
        print(file.read())

else:
  print("Your choice isn't available")

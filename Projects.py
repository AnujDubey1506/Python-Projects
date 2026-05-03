# # # # Projects 

# # # # Attendence counting system

# # # # num = int(input("Enter the numbers of Students: "))
# # # # student = []
# # # # attendence = {}
# # # # present = 0
# # # # absent = 0 
# # # # for i in range(num):
# # # #     Name = input("Enter Name of the student: ")
# # # #     student.append(Name)
# # # # for members in student:
# # # #     status = input("Enter P/A: ").lower()
# # # #     if status == "p" :
# # # #         attendence[members] = "Present"
# # # #         present +=1
# # # #     else:
# # # #         attendence[members] = "Absent"
# # # #         absent +=1
# # # # print(attendence)
# # # # print(present)
# # # # print(absent)


# # # # To Do list project 
# # # Tasks = []
# # # print("=== Menu ===")
# # # print("---Add Task : 1 ---")
# # # print("---View Task: 2 ---")
# # # print("---Delete Task: 3 ---")
# # # print("---Exit : 4 ---")

# # # while True:
# # #     try:
# # #         choice = int(input("Enter your Choice from the Menu: "))
# # #     except:
# # #         print("Enter the Valid option")
# # #         continue
# # #     if choice == 1:
# # #         your_task = input("Enter Your Task: ")
# # #         Tasks.append(your_task)
# # #     elif choice == 2:
# # #         for i in range(len(Tasks)):
# # #             print(i,Tasks[i])
# # #     elif choice == 3:
# # #         index = int(input("Enter the Task number you want to remove: ")) - 1
# # #         if 0<=index<len(Tasks):
# # #           removed = Tasks.pop(index)
# # #           print(removed,'is removed from your to do list')
# # #         else:
# # #             print('please enter the valid index')
# # #     elif choice == 4:
# # #         print("Exiting")
# # #         break
# # #     else:
# # #         print("please Enter valid option")

# # Banking system
# import random
# import json

# def Load_data():
#     try:
#         with open ("BankFile.json","r") as f:
#            return json.load(f)
#     except FileNotFoundError:
#            return{}
        
# def save_data(Bank):
#     with open("BankFile.json" ,"w") as f:
#         return json.dump(Bank,f,indent = 4)

# Bank = Load_data()
# print("=== Menu ===")
# print("---Create Your Account:      1 ---")
# print("---View Your Account number: 2 ---")
# print("---Deposit Money:            3 ---")
# print("---WithDraw Money:           4 ---")
# print("---Check balance:            5 ---")
# print("---Exit:                     6 ---")

# while True:
#     try:
#         choice = int(input("Enter the option from Menu: "))
#     except:
#         print("Invalid Option! please enter valid option")
#         continue
#     if choice == 1:
#       Name = input("Enter Your Name: ")
#       found = False
#       for acc in Bank.values():
#         if acc["name"].lower() == Name.lower():
#             print("Account is already Exists")
#             found = True
#             break
#       if not found:
#            Account_number = str(random.randint(1000000000,9999999999))
#            Bank[Account_number] = {
#                 "name" : Name,
#                 "Bank balance" : 0
#             }
#            print("Your account is sucessfully created!")
#            print(Account_number,'is your Account number')
#            save_data(Bank)
#     elif choice == 2:
#         for x,y in Bank.items():
#             print("Name", y["name"])
#             print("Account Number: ",x)
       
#     elif choice == 3:
#         Input_AC = input("Enter your account number")
#         if Input_AC in Bank:
#             deposit_amount = int(input("Enter the Amount to deposit in your account"))
#             if deposit_amount > 0:
#                 Bank[Input_AC]['Bank balance'] += deposit_amount
#             else:
#                 print("Enter please Valid amount")  
#         save_data(Bank)
#     elif choice == 4:
#         Input_AC = input("Enter your account number")
#         if Input_AC in Bank:
#             withdrawal_amount = int(input("Enter the Amount to withdraw from your account"))
#             if withdrawal_amount < Bank[Input_AC]['Bank balance']:
#                 Bank[Input_AC]['Bank balance'] -= withdrawal_amount
#             else:
#                 print("Enter please Valid amount")
#         save_data(Bank)
#     elif choice == 5:
#         Input_AC = input("Enter your account number")
#         if Input_AC in Bank:
#              print(Bank[Input_AC]['Bank balance'])
#     elif choice == 6:
#         print("Exiting")
#         break



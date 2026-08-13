# # # calculator .py
# # num1=int(input("Enter the value of num1 := "))
# # num2=int(input("Enter the value of num2 := "))
# # opr=(input("Enter the operator := "))
# # if(opr=="+"):
# #    print(num1+num2)
# # elif(opr=="-"):
# #    print(num1-num2)
# # elif(opr=="*"):
# #    print(num1*num2)
# # elif(opr=="/"):
# #    print(num1/num2)
# # elif(opr=="%"):
# #    print(num1%num2)

# # from pycaw.pycaw import AudioUtilities, ISimpleAudioVolume
# # print("Pycaw imported successfully!")

# from pycaw.pycaw import AudioUtilities, ISimpleAudioVolume

# sessions = AudioUtilities.GetAllSessions()
# print("Pycaw imported successfully! Number of sessions:", len(sessions))


from pycaw.pycaw import AudioUtilities, ISimpleAudioVolume

sessions = AudioUtilities.GetAllSessions()
print("Pycaw imported successfully! Number of sessions:", len(sessions))

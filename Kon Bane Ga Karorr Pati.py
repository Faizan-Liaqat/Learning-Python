print()

print('Welcome to "Kon Bane Ga Caror Pati"')
name = input("Whats Your Name :")

print()

print("Hey",name)

print()

print('''INFORMATION:
    I will ask you some questions.
    Each question will raise your bank balance and we will show it.
    Your one wrong answer will take your all profit away, So be careful.
    You can credit your profit and exit by command "credit".
    Enter option number, not name or alphabet.
    Lets begin the game''')

print()

ba=input("Tell me your acount no. to proceed :")

print()

bb=0
if bb==0:
    f1= input("""Which is natural satellite.
              {1.Sun   2.Earth   3.Moon   4.NASA Satellite}. :""")
    if f1=="3":
        print(f"Congratulations! The answer is correct.\nYour bank balance is {bb}Rs.")
        bb=1000
    elif f1=="credit":
        print(f"{bb}Rs is transfered in your bank account.")
    else :
        print(f"Correct answer is 3.Moon .\n Sorry,You can't proceed with this game now.\nYou got {bb} Rs.")
        bb=0

    print()

    if bb==1000:
        f2 = input("""Is there exist any Gravitational force in space.
                   {yes/no}. :""")
        if f2=="yes":
            print(f"Congratulations! The answer is correct.\nYour bank balance is {bb} Rs.")
            bb=2000
        elif f2=="credit":
            print(f"{bb} Rs. is transferred in your bank account.")
        else :
            print(f"Correct answer is 'yes'.\nSorry,You can't proceed with this game now.\nYou got {bb} Rs.")
            bb=1000
    
    print()
    
    if bb==2000:
        f3= input('''I speak without mouth.
                  And hear without ears.
                  I have no body but.
                  I came alive with wind.
                  Who am I.
                  {1.Wind   2.Echo   3.Wave   4.Shallow water}:''')
        if f3=="2":
            print(f"Congratulations! The answer is correct.\nYour bank balance is {bb} Rs.")
            bb="4k"
        elif f3=="credit":
            print(f"{bb} RS. is transferred in your bank account.")
        else :
            print(f"Correct answer is 2.Echo .\n Sorry,You can't proceed with this game now.\nYou got {bb} Rs.")
            bb=2000

    print()

    if bb=="4k":
        f4=input('''You measure my life in hours.
                 I serve you by expiring.
                 I'm quick when I'm thin and slow.
                 When I'm fat, wind is my enemy.
                 {1.Polen of flower   2.Air plane   3.Kite   4.Candle}. :''')      
        if f4=="4":
            print(f"Congratulations! The answer is correct.\nYour bank balance is {bb} Rs.")
            bb="10k"
        elif f4=="credit":
            print(f"{bb} Rs. is transferred in your bank account.")
        else :
            print(f"Correct answer is 4.Candle .\nSorry,You can't proceed with this game now.\nYou got {bb} Rs.")
            bb="4k"
    
    print()
    
    if bb=="10k":
        f5=input('''I have cities,but no houses.
                 I have mountains,but no trees.
                 I have water,but no fishes.
                 {1.Globe   2.Earth   3.My mind   4.Map}. :''')
        if f5=="4":
            print(f"Congratulations! The answer is correct.\nYour bank balance is {bb} Rs.")
            bb="50k"
        elif f5=="credit":
            print(f"{bb} Rs. is transferred in your bank account.")
        else :
            print(f"Correct answer is 4.Map .\nSorry,You can't proceed with this game now.\nYou got {bb} Rs.")
            bb="10k"
    
    print()
    
    if bb=="50k":
        f6=input('''First time, you see boat filled with people.
                 When you enter in that boat.
                 You didn't see a single person.
                 What happens.
                 {1.its an ellusion  2.all are married   3.boat sank with water wave   4.correct answer is 1,2,3}. :''')        
        if f6=="2":
            print(f"Congratulations! The answer is correct.\nYour bank balance is {bb} Rs.")
            bb="1L"
        elif f6=="credit":
            print(f"{bb} Rs. is transferred in your bank account.")
        else :
            print(f"Correct answer is 2.all are merried .\nSorry,You can't proceed with this game now.\nYou got {bb} Rs.")
            bb="50k"

    print()
    
    if bb=="1L":
        f7=input('''Which letter is the black hole of MATHS.
                 {1."9"   2."7"   3."4"   4."6"}. :''')
        if f7=="3":
            print(f"Congratulations! The answer is correct.\nYour bank balance is {bb} Rs.")
            bb="10L"
        elif f7=="credit":
            print(f"{bb} Rs. is transferred in your bank account.")
        else :
            print(f"Correct answer is 3.'4' .\nSorry,You can't proceed with this game now.\nYou got {bb} Rs.")
            bb="1L" 
    
    print()
    
    if bb=="10L":
        f8=input('''I come from a mine.
                 And get sorrounded by a wood.
                 Kids use me.
                 {1.Salt   2.Coal   3.all the options   4.Pencil}. :''')
        if f8=="4":
            print(f"Congratulations! The answer is correct.\nYour bank balance is {bb} Rs.")
            bb="30L"
        elif f8=="credit":
            print(f"{bb} Rs. is transferred in your bank account.")
        else :
            print(f"Correct answer is 4.Pencil .\nSorry,You can't proceed with this game now.\nYou got {bb} Rs.")
            bb="1L" 
    
    print()
    
    if bb== "30L":
        f9=input("""We all write '4' in '5'.
                 Determine language of "5".
                 {1.English   2.Roman   3.Greek   4.Maths}. :""")
        if f9=="1":
            print(f"Congratulations! The answer is correct.\nYour bank balance is {bb} Rs.")
            bb="65L"
        elif f9=="credit":
            print(f"{bb} Rs. is transferred in your bank account.")
        else :
            print(f"Correct answer is 1.English .\nSorry,You can't proceed with this game now.\nYou got {bb} Rs.")
            bb="1L"
            
    print()
    
    if bb=="65L":
        f10=input('''How many times I've asked something including this. [hint:its Q10].
                  {1."11"   2."10"   3."12"   4."13"} :''')
        if f9=="1":
            print(f"Congratulations! The answer is correct.\nYour bank balance is {bb} Rs.")
            bb="1crore"
        elif f9=="credit":
            print(f"{bb} is transferred in your bank account.")
        else :
            print(f"Correct answer is 1.English .\nSorry,You can't proceed with this game now.\nYou got {bb} Rs.")
            bb="65L"
    
    print()
    
    if bb=="1crore":
        print("Congrats! You won the game.\n I am transfering 1 crore Rs. to your account but ")
        print()
        f11=input("First you tell me that HOW MANY '0' ARE THERE IN '1crore Rs.'\n('credit'command is not available here)\n{1.'0'   2.'1'   3.'7'   4.'8'}:")
        if f11 =="1":
            print()
            print("You are super genius.\nWhy you need money.\nForget it and make money.\n01010101001010110")
        else:
            print()
            print("You lost the game.\nJa shakal dho kr a.\nAya bara CRORE PATI banne.\nHEHEHEHEHHEHHEH")
print()
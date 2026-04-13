try :
    correct_pin = 1234
    attemps = 3

    while attemps > 0:
        pin = int(input("Enter PIN:"))

        if pin == correct_pin:
            print("Access Granted")
            break
        else:
            attemps -= 1
            print("Wrong pin. Attempts left:",attemps)
        if attemps == 0:
            raise Exception("Card Blocked")
      except valueerror:
        print("Invalid PIN format")
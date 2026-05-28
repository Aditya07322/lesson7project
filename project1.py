check_age = input("Did you check your age? (Yes/No):").strip().upper()

if check_age == 'Y':
  print("You are allowed")
else:
  
  atten = int(input("Enter the correct age : "  ))

  if atten >= 50:
    print("Allowed")
  else:
      print("Not allowed")
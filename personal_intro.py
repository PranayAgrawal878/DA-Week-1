a = input("Please state your name: ")

print(f"Hello {a}! May I know how old you are?")
b = input()

c = input("Nice! Are you married? ")

if c.lower() == "yes":
    print("Congratulations! How many years have you been together?")
else:
    print("Ohh great! I think you are focusing on your career first?")

d = input("What are your hobbies? ")
e = input ("Sorry i forgot to ask initially but where are you from?")

print(f"Nice, thank you for this! Now I know your name is {a}, you are {b} years old from {e} and like {d}.")
input("\nPress Enter to exit...")
#exercices 1 
print("Hello world\n" * 4)
#exexrcices 2
base = 99 
exponent = 3 
multiplier = 8 

result = base ** exponent 
final_result = result * multiplier
print(final_result)
#exercices 3 
my_name = "Gemini"

user_name = input("What's your name? ").strip().title()


if user_name == my_name:
  print(f"No way! My name is {my_name} too! Are we long-lost digital twins?")
else:
  print(f"Well, {user_name}, it's nice to meet you! My name is {my_name}. I guess one of us has the cooler name... (it's probably me).")

  #exercise 4
  taille_str = input("Quelle est votre taille en centimètres ? ")
taille_cm = int(taille_str)

if taille_cm > 145:
    print("Vous êtes assez grand pour monter !")
else:
    print("Désolé, vous devez encore grandir un peu pour pouvoir monter.")

    # exercices 5 
my_fav_numbers = {7, 13, 21, 42}
print(f"My initial favorite numbers: {my_fav_numbers}")


my_fav_numbers.add(8)
my_fav_numbers.add(100)
print(f"After adding two new numbers: {my_fav_numbers}")


removed_number = my_fav_numbers.pop()
print(f"The number {removed_number} was removed.")
print(f"My numbers after removing one: {my_fav_numbers}")

friend_fav_numbers = {5, 13, 99, 101}
print(f"My friend's favorite numbers: {friend_fav_numbers}")


our_fav_numbers = my_fav_numbers.union(friend_fav_numbers)
print(f"Our combined favorite numbers: {our_fav_numbers}")

#exercices 6
mon_tuple = (1, 2, 3)
print(f"Tuple original : {mon_tuple}")
nouveau_tuple = mon_tuple + (4, 5) 

print(f"Nouveau tuple : {nouveau_tuple}")
#exercices 7


basket = ["Banana", "Apples", "Oranges", "Blueberries"]
print(f"Initial basket: {basket}")


basket.remove("Banana")
print(f"After removing Banana: {basket}")


basket.remove("Blueberries")
print(f"After removing Blueberries: {basket}")


basket.append("Kiwi")
print(f"After adding Kiwi: {basket}")

basket.insert(0, "Apples")
print(f"After adding Apples to the beginning: {basket}")


apple_count = basket.count("Apples")
print(f"There are {apple_count} apples in the basket.")


basket.clear()
print(f"After emptying the basket: {basket}")

print(f"Final basket: {basket}")
#exercices 8


sandwich_orders = [
    "Tuna sandwich", "Pastrami sandwich", "Avocado sandwich", 
    "Pastrami sandwich", "Egg sandwich", "Chicken sandwich", "Pastrami sandwich"
]


finished_sandwiches = []

print(f"Initial orders: {sandwich_orders}\n")


print("The deli has run out of pastrami. Removing all pastrami orders.")


while "Pastrami sandwich" in sandwich_orders:
    sandwich_orders.remove("Pastrami sandwich")

print(f"The updated order list is: {sandwich_orders}\n")


print("Preparing the remaining sandwiches...")


while sandwich_orders:
  
    current_sandwich = sandwich_orders.pop(0) 
    
   
    print(f"  Making your {current_sandwich.lower()}...")
    
   
    finished_sandwiches.append(current_sandwich)

print("\n--- All sandwiches have been made! ---")


for sandwich in finished_sandwiches:
   
    print(f"I made your {sandwich.lower()}")


print(f"\nRemaining items in sandwich_orders: {sandwich_orders}")










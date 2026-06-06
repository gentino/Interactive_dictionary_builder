#import time module
import time 


# INITIALIZE STORAGE LISTS
dictionary_keys = [] # Stores the dictionary keys entered by the user
dictionary_values = [] # Stores the dictionary values entered by the user


# COLLECT ITEMS FOR KEY LIST
print("Populate list one (dictionary_keys)")

while True:

    key_item = input("Enter an item for list one: ").strip() # Accept and clean user input
    dictionary_keys.append(key_item) # Store the key in the list

    # get user responds on if  done entering item
    completion_status = input("Are you through? (yes/no): ").strip().lower()

    # Exit loop if user is done
    if completion_status == "yes":
        break 

print() #print an empty line

# COLLECT ITEMS FOR VALUE LIST
print("Populate List two (dictionary_values)")

while True:
    
    value_item = input("Enter an item for list 2: ").strip() # Accept and clean user input    
    dictionary_values.append(value_item) # Store the value in the list

    # get user responds on if  done entering item
    completion_status = input("Are you through? (yes/no): ").strip().lower()

    # Exit loop if user is done
    if completion_status == "yes":
        break

# -------------------
#VALIDATE  LIST LENGTH
# A dictionary requires each key to have a corresponding value.
# Therefore, both lists must contain the same number of items.
if len(dictionary_keys) != len(dictionary_values):

    print("\nError: The number of keys (items in list one ) does not match with the number of values(items in list2).")

else:
    # Inform user that validation succeeded
    print("\nLengths match. Proceeding",end="",flush=True)

    # Display a simple loading animation
    for _ in range(3):
        time.sleep(1)
        print(".", end="", flush=True)

    print()

    # CREATE DICTIONARY
    generated_dictionary = {} # Initialize an empty dictionary

    # Populate dictionary using matching indices
    for index in range(len(dictionary_keys)):
        generated_dictionary[dictionary_keys[index]] = dictionary_values[index]


    # DISPLAY RESULT
    print("\nGenerated Dictionary:")
    print(generated_dictionary)
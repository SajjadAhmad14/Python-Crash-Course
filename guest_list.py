# Create guest list withy three guests
guest_list = ['Alice', 'Bob', 'Charlie']
# Invite each guest to dinner
for guest in guest_list:
    print(f"Dear {guest}, you are cordially invited to dinner at my place!")

# Print the name of the second guest as he can't make it
print(f"\nUnfortunately, {guest_list[1]} can't make it to dinner.")
# Replace the second guest with a new one and print the new invitation
del guest_list[1]
guest_list.insert(1, 'David')

for guest in guest_list:
    print(f"Dear {guest}, you are cordially invited to dinner at my place!")

print("\nGood news! I found a bigger table, so I can invite more guests.")
guest_list.insert(0, 'Eve')
guest_list.insert(2, 'Frank')
guest_list.append("Grace")

for guest in guest_list:
    print(f"Dear {guest}, you are cordially invited to dinner at my place!")

print("\nUnfortunately, the new table won't arrive in time, so I can only invite two guests.")

for i in range(len(guest_list) - 2):
    removed_guest = guest_list.pop()
    print(f"Sorry {removed_guest}, I can't invite you to dinner.")

for guest in guest_list:
    print(f"Dear {guest}, you are cordially invited to dinner at my place!")

for i in range(len(guest_list)):
    del guest_list[0]

print(guest_list)

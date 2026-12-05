print()
event_name = input("What is the name of the event or occasion? ")
cost = float(input("What is the bill amount? "))
service_charge = float(
    input("How much would you like to add as a tip or service charge? ")
)
group_size = int(input("What is your group size? "))
grand_total = cost + service_charge
total_per_person = grand_total / group_size

print()
print("🤑 Welcome to PayUp!")
print()
print(f"Here's the breakdown for dinner at {event_name}:")
print()
print(f"Cost: ${cost}")
print(f"Service charges: ${service_charge}")
print(f"Group size: {group_size}")
print(f"Grand total: ${grand_total}")
print()
print(f"Each person must PayUp: ${round(total_per_person)}")

print()
event_name = input("What is the name of the event or occasion? ")
cost = float(input("What is the bill amount? "))
service_charge = float(
    input(
        "How much would you like to add as a tip or service charge? (e.g. 20 for 20%): "
    )
)
group_size = int(input("How many people were in your group? "))

service_charge_total = float((service_charge / 100) * cost)

grand_total = float(cost + service_charge_total)

total_per_person = float(grand_total / group_size)

print()
print("🤑 Welcome to PayUp!")
print()
print(f"Here's the breakdown for dinner at {event_name}:")
print()
print(f"Cost: ${cost}")
print(f"Service charges: ${service_charge_total}")
print(f"Group size: {group_size}")
print(f"Grand total: ${grand_total}")
print()
print(f"Each person must PayUp: ${round(total_per_person)}")

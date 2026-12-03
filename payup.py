event_name = "Holy Dough"
cost = 158
service_charge = (cost / 100) * 10
group_size = 8
grand_total = cost + service_charge
total_per_person = grand_total / group_size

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

def atm_machine(amount):
    amount = int(amount)
    # notes = [2000, 500, 100]
    distribution = {}
    if amount >= 2000:
        distribution[2000] = 1
        amount -= 2000
    if amount >= 500:
        distribution[500] = 3
        amount -= 3 * 500
    if amount >= 100:
        distribution[100] = amount // 100
        amount -= distribution[100] * 100

    print("Note distribution:")
    for note, count in distribution.items():
        print(f"₹{note} x {count}")


amount = input("Enter the amount: ")
print("Entered amount:", amount)
atm_machine(amount)

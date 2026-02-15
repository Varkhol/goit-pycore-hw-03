import random

def get_numbers_ticket(min, max, quantity):
    
    if min >= 1 and max <= 1000 and quantity <= max - min + 1:
        lottery_numbers = random.sample(range(min, max+1),quantity)
        lottery_numbers_sorted = sorted(lottery_numbers)
        return lottery_numbers_sorted
    else:
        return []

print(get_numbers_ticket(999,1000,1))
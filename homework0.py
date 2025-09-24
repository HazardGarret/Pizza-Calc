## CONSTANTS SHOULD GO BELOW THIS COMMENT ##
PI = 3.14159265
PEOPLE_PER_LARGE = 7
PEOPLE_PER_MEDIUM = 3
PEOPLE_PER_SMALL = 1
DIAMETER_LARGE = 20
DIAMETER_MEDIUM = 16
DIAMETER_SMALL = 12
RADIUS_LARGE = DIAMETER_LARGE / 2
RADIUS_MEDIUM = DIAMETER_MEDIUM / 2
RADIUS_SMALL = DIAMETER_SMALL / 2
LARGE_GUEST_AREA = PI * (RADIUS_LARGE * RADIUS_LARGE)
MEDIUM_GUEST_AREA = PI * (RADIUS_MEDIUM * RADIUS_MEDIUM)
SMALL_GUEST_AREA = PI * (RADIUS_SMALL * RADIUS_SMALL)
COST_LARGE = 14.68
COST_MEDIUM = 11.48
COST_SMALL = 7.28


def main():



    guest_number = int(input("Please enter how many guests to order for: "))
    

  #  if guest_number >= PEOPLE_PER_LARGE:
    large_pizza_required = guest_number // PEOPLE_PER_LARGE
    large_pizza_remainder = guest_number % PEOPLE_PER_LARGE
    medium_pizza_required= large_pizza_remainder // PEOPLE_PER_MEDIUM
    medium_pizza_remainder = large_pizza_remainder % PEOPLE_PER_MEDIUM
    small_pizza_required = medium_pizza_remainder // PEOPLE_PER_SMALL
    small_pizza_remainder = medium_pizza_remainder % PEOPLE_PER_SMALL
    if small_pizza_remainder == 1:
        small_pizza_required += 1
    l_square_inches = LARGE_GUEST_AREA * large_pizza_required
    m_square_inches = MEDIUM_GUEST_AREA * medium_pizza_required
    s_square_inches = SMALL_GUEST_AREA * small_pizza_required
    total = l_square_inches + m_square_inches + s_square_inches
    food_per_guest = total / guest_number
    cost = (COST_LARGE * large_pizza_required) + (COST_MEDIUM * medium_pizza_required) + (COST_SMALL * small_pizza_required)
    print(f"{large_pizza_required} large pizzas, {medium_pizza_required} medium pizzas, and {small_pizza_required} small pizzas will be needed. ")
    print(f"A total of {total:.2f} square inches of pizza will be ordered ({food_per_guest:.2f} per guest)")


    tip = input("Please enter the tip as a percentage (i.e. 10 means 10%) ")
    tip_amount = (int(tip) / 100)
    tip_total_amount = tip_amount * cost
    cost_total = tip_total_amount + cost
    print(f"The total cost of the event will be: ${cost_total:.2f}.")



if __name__ == "__main__":
    main()




    
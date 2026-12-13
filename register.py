def f(s, c):
    # c is the price in cents
    # s is the type of change, 1: most change, 2: least change
    # needs to return the exact change in tender
    tender = [0, 0, 0, 0, 0, 0]

    if s == 1:
      
        tender = [0, 0, 0, 0, 0, c]
        return tender

    elif s == 2:
       
        for index, i in enumerate([100, 50, 25, 10, 5, 1]):
            if i > c:
                continue

            minus = c // i         
            tender[index] = minus
            c = c - (minus * i)     

        return tender

    else:
        return []


def register(price, paid):

    change_cents = round((paid - price) * 100)   # converted price from dollars to cents so I dont get back a long decimal

    print("Your change is $%.2f" % (change_cents / 100))


register(1.50, 5)


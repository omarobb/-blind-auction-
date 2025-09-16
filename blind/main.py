import  art
print(art.logo)
stop=True

cast={}
while stop:
    name=input("What is your name?: ")
    bid=int(input("What is your bid?: $"))

    cast[name]=bid
    new=input("Are there any other bidders? Type 'yes or 'no'.").lower()
    if new=='yes':
        print("\n"*100)
    elif new=='no':
        stop=False

x=0
win=''
for name in cast:
    bids_amount=cast[name]
    if bids_amount>x:
        x=bids_amount
        win=name

print(f"\nThe winner is {win} with a bid of ${x}")

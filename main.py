class Computer:
    def __init__(self):
        self.__setmaxprice = 900

    def sell(self):
        print("Selling Price: {}".format(self.__setmaxprice))

    def maxprice(self, price):
        self.__setmaxprice = price

c = Computer()
c.sell()

# change the price
c.__maxprice = 1000
c.sell()

c.maxprice(1200)
c.sell()
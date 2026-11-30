
class Cashier:

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.count = 0
        self.price = dict(zip(products, prices))

    def getBill(self, product, amount):
        self.count += 1
        bill = 0

        for p, a in zip(product, amount):
            bill += self.price[p] * a

        if self.count % self.n == 0:
            bill *= (100 - self.discount) / 100

        return float(bill)


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
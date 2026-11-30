class Cashier(object):

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.price = dict()
        for product, price in zip(products, prices):
            self.price[product] = price
        self.count = 0       

    def getBill(self, product, amount):
        self.count += 1
        payment = 0.0

        for k, n in zip(product, amount):
            payment += self.price[k] * n
        if self.count % self.n == 0:
            payment -= payment * self.discount / 100
        return payment

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
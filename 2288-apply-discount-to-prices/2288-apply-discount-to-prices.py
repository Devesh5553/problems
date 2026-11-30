class Solution(object):
    def discountPrices(self, s, discount):
        res = ""
        c = 0

        while c < len(s):
            price = ""

            if s[c] == "$" and (c == 0 or s[c-1] == " "):
                curr = c + 1

                while curr < len(s) and s[curr].isdigit():
                    price += s[curr] 
                    curr += 1

                if price and (curr == len(s) or s[curr] == " "):
                    finPrice = float(price) * ((100 - discount) / 100.0) 
                    res += "$" + "{:.2f}".format(finPrice)
                    c = curr
                    
                else:
                    res += s[c:curr]
                    c = curr

            else:
                res += s[c] 
                c += 1
            #print(c, curr, upd, s)
        return res
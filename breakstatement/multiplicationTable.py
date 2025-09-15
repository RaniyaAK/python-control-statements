#4.multiplication table of 7 breaks when results exceeds 50.✅

num=7
for i in range (1,11):
     product = num*i
     if product > 50:
        break
     print(f"{num} x {i} = {product}")
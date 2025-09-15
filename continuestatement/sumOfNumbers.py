#4.sum of numbers from 1 to 10 by skipping multiples of 3.✅

sum=0
for i in range(1,11):
  if i % 3 == 0:
    continue
  sum+=i
print(sum)
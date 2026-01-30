import numpy as np
arr1 = np.array([1,2,3,4,5])
arr2 = np.array([1,2,3,4,5])

sum3 = arr1 + 3
# sum = arr1 + arr2
sum = np.add(arr1,arr2)
# sub = arr1 - arr2
sub = np.subtract(arr1,arr2)
# multi = arr1 * arr2
multi = np.multiply(arr1,arr2)
# divi = arr1 / arr2
divi = np.divide(arr1,arr2)
# modual = arr1 % arr2
modual = np.mod(arr1,arr2)
# power = arr1**arr2
power = np.power(arr1,arr2)
print(sum3)
print(sum)
print(sub)
print(multi)
print(divi)
print(modual)
print(power)
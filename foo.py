def is_divisible_by_k(x, k):
    """
## 1.Fixed function, replaced assert 
    """
    return x % k == 0

""" 
## 2.Replaced tupple with a list"""
x = []
"""
##  3.Fixed range issue"""
for i in range(1001):
""" 
## 4. Fixed vatiable x with i
## 5.Included 7 inside the condition
## 6.Removed 3 as is not part of the conditions
## 7.Fixed code, + no duplicates"
##8. Changes operators & and | for or"""
    if is_divisible_by_k(i, 2) or is_divisible_by_k(i, 5) or is_divisible_by_k(i, 7):
        x.append(i)


print(sum(x))

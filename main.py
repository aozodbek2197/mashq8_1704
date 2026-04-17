# 1-mashq
nums = [5, 2, 8, 1]
print(sorted(nums)[:2])
# 2-mashq
d = {"a": 1, "b": 2, "c": 4}
print({k: v for k, v in d.items() if v % 2 == 0})
# 3-mashq
a = [1, 2]
b = ["a", "b"]
print(list(zip(a, b)))
# 4-mashq
lst = [(1, 2), (3, 4)]
print([x[1] for x in lst])
# 5-mashq
words = ["hi", "hello"]
print([len(w) for w in words])

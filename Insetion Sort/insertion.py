a = []
n = int(input("Enter array size: "))

for i in range(n):
    a.append(int(input("Enter element: ")))

for i in range(1, n):
    key = a[i]
    j = i - 1

    while j >= 0 and a[j] > key:
        a[j + 1] = a[j]
        j = j - 1

    a[j + 1] = key

print("Sorted array:", a)
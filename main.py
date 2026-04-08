# 1
h = input("hujjat topshirdingizmi?: ")
s = input("suhbatdan otdingizmi?: ")
t = input("testdan otdingizmi?: ")

if h == "ha" and s == "ha" and t == "ha":
    print("Siz ishga qabul qilindingiz")
elif h == "yoq":
    print("avvalo hujjatni topshring")
elif h == "ha" and s == "yoq":
    print("suhbatdan otmagansiz")
elif h == "ha" and s == "ha" and t == "yoq":
    print("test natijalari yetarli emas")
else:
    print("jarayon davom etmoqda")


# 2
f = input("soz kiriting: ").split()

text = ""
for i in f:
    text += i[0]

print(text)

# 3
r = [4, 7, 2, 5, 1, 10]
print(r)

t = []

for i in range(len(r)):
    t.append(i * r[i])

print(t)

# 4
words = ["dasturlash", "kitob", "shunday", "kompyuter", "ilm", "maktab"]

a = ""
b = ""

for word in words:
    if len(word) > len(b):
        second = b
        first = word
    elif len(word) > len(b):
        second = word

print(a)
print(b)

# 5
a = input("soz kirit: ")
print(a)

for b in a:
    print(f"1-{b}")

# 6
n = input("Ism kiriting: ")

if len(n) <= 2:
    print(n)
else:
    res = n[0] + "X" * (len(n) - 2) + n[-1]
    print(res)

# 7
my = ("a", "b", "c", "d")

res = tuple(enumerate(my))

print(res)

# 8
t = ("apple", "banana", "ok")

res = tuple(s[::-1] for s in t)

print(res)


# 9
d = {"a": "1", "b": "2"}

n = {v: k for k, v in d.items()}

print(n)

# 10
a = input("hayvonb kirit: ")

if a == "it":
    print("vov")
elif a == "mushuk":
    print("miyov")
elif a == "sigir":
    print("muu")
else:
    print("bunday hayvon yoq")

# 11
d = int(input("son kirit: "))

def h(a):
    if a > 90:
        print("A")
    elif 70 < a <= 89:
        print("B")
    elif 60 < a <= 69:
        print("C")
    elif a <= 50:
        print("D")

h(d)

# 12
d = list(input("ism kirit: "))

def h(a):

    if len(a) <= 3:
        print("juda qisqa")
    elif len(a) <= 5:
        print('normal')
    elif len(a) >= 6:
        print("uzun")

h(d)

# 13
x = lambda a, b: a + b
print(x("ali", "vali"))

# 14
x = lambda a: a * 60
print(x(6))

# 15
a = lambda s: "ruxsat" if s >= 18 else "taqiqlanadi"
print(a(7))

# 16
x = lambda a: False if a[-3] == '.uz' else True
print(x('jamol.uz'))

# 17
s = ["apple", "banana", "cherry", "avocado", "grape", "strawberry"]
print(s)

g = list(filter(lambda x: len(x) >= 5 and x == "a", s))
print(g)

# 18
roy = [3, 126, 4.21, 701, 99.9, 1001, 100, 7]
print(roy)

a = list(filter(lambda d: isinstance(d, int) and 100 <= d <= 999, roy))
print(a)

# 19
v = ["google.com", "example.uz", "test.uz", "mail.ru"]
print(v)

d = list(filter(lambda a: a[-3:] == ".uz", v))
print(d)

# 20
u = [15, 5, 14, 70, 29, 25, 35, 7, 140]
print(u)

d = list(filter(lambda a: a % 7 == 0 and a % 5 == 0, u))
print(d)

# 21
t = [105, 50, 14, 701, 2900, 25, 10, 790]
print(t)

u = list(filter(lambda a: a % 10 == 0, t))
print(u)

# 22
y = ["itparkdagi", "dasturbek", "professional", "bolalar", "mayli", "qizlar"]
print(y)

t = list(filter(lambda a: len(a) % 2 == 0, y))
print(t)

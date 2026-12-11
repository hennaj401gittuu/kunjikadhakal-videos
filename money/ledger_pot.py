"""The Magic Pot: Mathai puts ALL his money in a pot; it doubles, he pays Jaffer 200; three times; pot empty.
How much did he put in? Brute force every start amount 1..100000 (whole rupees, never negative)."""
def run(x):
    for _ in range(3):
        x *= 2
        if x < 200: return None
        x -= 200
    return x
sols = [x for x in range(1, 100001) if run(x) == 0]
print(sols); assert sols == [175]
x = 175; trace = []
for k in range(3): x = 2*x; trace.append(x); x -= 200; trace.append(x)
print(trace); assert trace == [350, 150, 300, 100, 200, 0]
print('ANSWER: ₹175 (350-200=150, 300-200=100, 200-200=0); Jaffer got ₹600, Mathai lost ₹175')

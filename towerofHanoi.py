# Tower of Hanoi - Rekursif
def hanoi(n, source, auxiliary, target):
    if n == 1:
        print(f"Pindahkan cakram 1 dari {source} ke {target}")
        return
    hanoi(n-1, source, target, auxiliary)
    print(f"Pindahkan cakram {n} dari {source} ke {target}")
    hanoi(n-1, auxiliary, source, target)

# Jalankan contoh
n = 3
print(f"Langkah-langkah memindahkan {n} cakram:")
hanoi(n, 'A', 'B', 'C')

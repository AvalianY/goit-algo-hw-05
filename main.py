import timeit


# =========================
# Boyer-Moore
# =========================
def build_shift_table(pattern):
    table = {}
    length = len(pattern)

    for index in range(length - 1):
        table[pattern[index]] = length - index - 1

    return table


def boyer_moore_search(text, pattern):
    shift_table = build_shift_table(pattern)
    i = 0

    while i <= len(text) - len(pattern):
        j = len(pattern) - 1

        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1

        if j < 0:
            return i

        char = text[i + len(pattern) - 1]
        shift = shift_table.get(char, len(pattern))
        i += shift

    return -1


# =========================
# Knuth-Morris-Pratt
# =========================
def compute_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(text, pattern):
    lps = compute_lps(pattern)

    i = 0
    j = 0

    while i < len(text):
        if pattern[j] == text[i]:
            i += 1
            j += 1

        if j == len(pattern):
            return i - j

        elif i < len(text) and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return -1


# =========================
# Rabin-Karp
# =========================
def rabin_karp_search(text, pattern):
    d = 256
    q = 101

    m = len(pattern)
    n = len(text)

    h = pow(d, m - 1) % q

    p = 0
    t = 0

    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for i in range(n - m + 1):
        if p == t:
            if text[i:i + m] == pattern:
                return i

        if i < n - m:
            t = (
                d * (t - ord(text[i]) * h)
                + ord(text[i + m])
            ) % q

    return -1


# =========================
# Читання файлів
# =========================
with open("article_1.txt", "r", encoding="windows-1251") as f:
    text1 = f.read()

with open("article_2.txt", "r", encoding="windows-1251") as f:
    text2 = f.read()


# =========================
# Підрядки
# =========================
existing_substring = "алгоритм"
fake_substring = "неіснуючийрядок123"


# =========================
# Функція тестування
# =========================
def benchmark(text, pattern, algorithm, name):
    time = timeit.timeit(
        lambda: algorithm(text, pattern),
        number=100
    )

    print(f"{name}: {time:.6f} секунд")


# =========================
# Тестування
# =========================
print("\n===== ARTICLE 1 =====")

print("\n--- Existing substring ---")
benchmark(text1, existing_substring, boyer_moore_search, "Boyer-Moore")
benchmark(text1, existing_substring, kmp_search, "KMP")
benchmark(text1, existing_substring, rabin_karp_search, "Rabin-Karp")

print("\n--- Fake substring ---")
benchmark(text1, fake_substring, boyer_moore_search, "Boyer-Moore")
benchmark(text1, fake_substring, kmp_search, "KMP")
benchmark(text1, fake_substring, rabin_karp_search, "Rabin-Karp")


print("\n===== ARTICLE 2 =====")

print("\n--- Existing substring ---")
benchmark(text2, existing_substring, boyer_moore_search, "Boyer-Moore")
benchmark(text2, existing_substring, kmp_search, "KMP")
benchmark(text2, existing_substring, rabin_karp_search, "Rabin-Karp")

print("\n--- Fake substring ---")
benchmark(text2, fake_substring, boyer_moore_search, "Boyer-Moore")
benchmark(text2, fake_substring, kmp_search, "KMP")
benchmark(text2, fake_substring, rabin_karp_search, "Rabin-Karp")
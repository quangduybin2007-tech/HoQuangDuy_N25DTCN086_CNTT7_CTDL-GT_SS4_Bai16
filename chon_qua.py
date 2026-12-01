from functools import lru_cache


def _make_counter():
    @lru_cache(maxsize=None)
    def count(n, k):
        if k == 0 or k == n:
            return 1
        return count(n - 1, k - 1) + count(n - 1, k)

    return count


def choose_count_v1(n, k):
    # Đệ quy có ghi nhớ: O(n*k) thời gian và bộ nhớ.
    if n < 0 or k < 0 or k > n:
        return 0
    counter = _make_counter()
    return counter(n, min(k, n - k))


def choose_count_v2(n, k):
    # Quy hoạch động một chiều: O(n*k) thời gian, O(k) bộ nhớ.
    if n < 0 or k < 0 or k > n:
        return 0
    k = min(k, n - k)
    if k == 0:
        return 1

    dp = [0] * (k + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        for j in range(min(i, k), 0, -1):
            dp[j] += dp[j - 1]
    return dp[k]


@lru_cache(maxsize=None)
def prize_message(n, k):
    # Dùng quy hoạch động: O(n*k) thời gian, O(k) bộ nhớ cho lần tính mới.
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."
    return f"Có {choose_count_v2(n, k)} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))

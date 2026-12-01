import platform
import timeit
from chon_qua import choose_count_v1, choose_count_v2, _make_counter


def main():
    print(platform.python_version(), platform.platform())
    print('n | k | v1 (s) | v2 (s) | calls | misses | hits')
    for n in (16, 18, 20, 22):
        k = n // 2
        t1 = min(timeit.repeat(lambda: choose_count_v1(n, k), number=200, repeat=5)) / 200
        t2 = min(timeit.repeat(lambda: choose_count_v2(n, k), number=200, repeat=5)) / 200
        counter = _make_counter()
        counter(n, k)
        info = counter.cache_info()
        print(f'{n} | {k} | {t1:.9f} | {t2:.9f} | {info.hits + info.misses} | {info.misses} | {info.hits}')


if __name__ == '__main__':
    main()

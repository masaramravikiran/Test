def grouped_odd_series(n):
    if n % 2 == 0:
        limit = n - 1
    else:
        limit = n
    series = [str(2*i-1) for i in range(1, limit+1, 1)]
    print(", ".join(series))



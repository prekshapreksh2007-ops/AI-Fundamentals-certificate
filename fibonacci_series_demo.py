def fibonacci_with_counter(n_terms):
    if n_terms <= 0:
        return [], 0

    a, b = 0, 1
    counter = 0
    series = []

    while counter < n_terms:
        series.append(a)
        a, b = b, a + b
        counter += 1

    return series, counter


series, total_steps = fibonacci_with_counter(6)
print("Series:", series)       
print("Counter:", total_steps)  

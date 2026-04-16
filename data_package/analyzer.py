def calculate_mean(num_list):
    num = 0;
    sum = 0;
    for n in num_list:
        sum += n
        num += 1

    return sum / num


def find_maximum(num_list):
    max = -2000000
    for n in num_list:
        if not isinstance(n, int):
            print("Data Error: Please make sure you only enter numbers separated by commas.")
            return None
        if n > max:
            max = n

    return max


def find_minimum(num_list):
    min = 2000000
    for n in num_list:
        if not isinstance(n, int):
            print("Data Error: Please make sure you only enter numbers separated by commas.")
            return None
        if n < min:
            min = n

    return min

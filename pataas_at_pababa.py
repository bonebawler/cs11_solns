def largest_bitonic_at_most(x):
    str_x = str(x)

    def find_bitonic(index, result, descending):
        if index == len(str_x):
            return result
        current = str_x[index]
        previous = result[-1]

        if not descending:
            if current < previous:
                descending = True
        else:
            if current > previous:
                return result

        return find_bitonic(index + 1, result + current, descending)

    def pad(result, index):
        if index == len(str_x):
            return result

        return pad(result + result[-1], index + 1)

    result = find_bitonic(1, str_x[0], False)
    result = pad(result, len(result))

    return int(result)

print(largest_bitonic_at_most(202))    
def second_frequent(s):
    freq = {}

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)

    print(sorted_freq[1][0])

second_frequent("aabbcccdddd")

def number_analyzer(total_num):

    total_len = len(total_num)

    larze_num = total_num[0]

    for j in range(0, total_len):
        if larze_num < total_num[j]:
            larze_num = total_num[j]

    smallest_num = total_num[0]

    for k in range(0, total_len):
        if smallest_num > total_num[k]:
            smallest_num = total_num[k]

    return total_num, total_len, larze_num, smallest_num

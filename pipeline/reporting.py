def report_validation(valid, invalid):
    count = 0
    for row in invalid:
        if "Order ID already used" in row['reason']:
            count = count + 1

    valid_count = len(valid)
    invalid_count = len(invalid)

    total_count = valid_count + invalid_count

    if total_count > 0:
        validation_success_rate = (valid_count / total_count) * 100
    else:
        validation_success_rate = 0

    return count, valid_count, invalid_count, validation_success_rate


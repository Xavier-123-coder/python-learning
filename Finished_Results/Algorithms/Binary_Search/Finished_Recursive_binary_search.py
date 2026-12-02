def find_number(numbers, target):
    if not numbers:
        return False
    
    middle = len(numbers)// 2

    if numbers[middle] == target:
        return True
    
    if numbers[middle] < target:
        return find_number(numbers[middle + 1:], target)

    if numbers[middle] > target:
        return find_number(numbers[:middle], target)
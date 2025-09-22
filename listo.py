def remove_duplicates(input_list):
    # Use a set to keep track of unique elements
    unique_elements = set()
    
    # Create a new list without duplicates
    result_list = []
    
    for item in input_list:
        if item not in unique_elements:
            unique_elements.add(item)
            result_list.append(item)
    
    return result_list

# Example usage:
input_list = [1, 2, 3, 4, 2, 3, 5, 6, 7, 7, 8]
result = remove_duplicates(input_list)

print("Original List:", input_list)
print("List without Duplicates:", result)

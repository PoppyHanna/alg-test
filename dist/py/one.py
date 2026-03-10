def merge_lists(list1, list2):
    i, j = 0, 0
    merged_list = []

    while i < len(list1) and j < len(list2):
        if list1[i] < list2[j]:
            merged_list.append(list1[i])
            i += 1
        else:
            merged_list.append(list2[j])
            j += 1

    merged_list.extend(list1[i:])
    merged_list.extend(list2[j:])
    return merged_list 

def merge_k_lists(lists):
    if not lists:
        return []
    
    result_list = lists[0]

    for i in range(1, len(lists)):
        result_list = merge_lists(result_list, lists[i])
        
    return result_list

if __name__ == "__main__":
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_list = merge_k_lists(lists)
    print("Відсортований список:", merged_list)
list_to_set = [1, 1, 2, 3, 3, 4, 5, 5, 6, 9, 9, 12, 14, 18]
print("LIST To SET")
print("Before Conversion (List) :", list_to_set)

hasil_set = set(list_to_set)
print("After Conversion (Set) :", hasil_set)

#////////////////////////////////////////////////////////////////////////////////////////////////

set_to_list = {"Pineapple", "Avocado", "Grapes", "Banana", "Lemon", "Raspberry", "Kiwi"}
print("\nSET To LIST")
print("Before Conversion (Set) :", set_to_list)

hasil_list = list(set_to_list)
print("After Conversion (List) :", hasil_list)

#////////////////////////////////////////////////////////////////////////////////////////////////

tuple_to_set = (1, 4, 4, 4, 8, 9, 10, 10, 16, 20, 20, 22, 26, 26, 30, 40, 48, 49)
print("\nTUPLE menjadi SET")
print("Before Conversion (Tuple) :", tuple_to_set)

hasil_set2 = set(tuple_to_set)
print("After Conversion (Set) :", hasil_set2)

#////////////////////////////////////////////////////////////////////////////////////////////////

set_to_tuple = {"Python", "Java", "C++", "XML", "Lua", "CSharp", "HTML"}
print("\nSET menjadi TUPLE")
print("Before Conversion (Set) :", set_to_tuple)

hasil_tuple = tuple(set_to_tuple)
print("After Conversion (Tuple) :", hasil_tuple)
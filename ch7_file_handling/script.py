import os
# os.mkdir("myfolder")
# os.removedirs("myfolder")
folder_name = "friends"



if not os.path.exists(folder_name):
    os.mkdir(folder_name)
    print("folder created")
else :
    print("file already exists")

friends = ["Alice", "Bob", "Charlie", "David", "Emma"]
file_path = os.path.join(folder_name,"friends.txt")
print(file_path)

# with open(file_path, "w") as file:
#     for friend in friends:
#         file.write(friend + "\n")

# print("all the friends have been written to the file")

# print("\n--- Read Entire File ---")
# with open(file_path, "r") as file:
#     data = file.read()
#     print(data)


# print("\n--- Read Line By Line ---")
# with open(file_path, "r"
#         print(line.strip())


new_friends = ["Frank", "Grace"]

with open(file_path, "a") as file:
    for friend in new_friends:
        file.write(friend + "\n")

print("\nNew friends added.")
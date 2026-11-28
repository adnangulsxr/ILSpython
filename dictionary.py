# d1={
#     "name":"adnan",
#     "age":19,
#     "cls":"datascience",
#     }
# print(d1["cls"])
# d1={
#     "name":"adnan",
#     "age":19,
#     "cls":"datascience",
#     }
# print(d1.keys())
# d1={
#     "name":"adnan",
#     "age":19,
#     "cls":"datascience",
#     }
# print(d1.values())
# d1={
#     "name":"adnan",
#     "age":19,
#     "cls":"datascience",
#     }
# print(d1.items())
result={
    156:["adnan",349,"69",],
    167:["asif",499,"99%"],
    189:["wamiq",249,"49%"],
    197:["siyaan",458,"93%"],
    200:["ikhlaq",489,"93%"],
}
roll_number=int(input("enter your roll number >> "))
print(result.get(roll_number))
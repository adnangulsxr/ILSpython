# for i in range(0,10):
#     print(i)
#     if i==1:    
#         break
# i=0
# while i<10:
#     print(i)
#     if i==5:
#         break
#     i+=1
##############################################################################
# for i in range(1,10):
#     if i==5:
#      continue
#     print(i)
# ##############################################################################
# l1=["ikhlaq",'wamiq','adil','adeel','imroaz']
# for name in l1:
#    if name=='adil':
#       continue
#    print(name)
   ################################################
# l1=["ikhlaq",'wamiq','adil','adeel','imroaz']
# for name in l1:
#    if name.startswith('a'):
#       pass
#    print(name)
#######################
# l1=["ikhlaq",'wamiq','adil','adeel','imroaz']
# i=len(l1)-1
# while i>-1:
#     print(l1[i])
#     i-=1

######################################
# task
l1=[90,84,67,52]
largest=l1[0]
for i in l1:
    if i > largest:
        largest=i
print("The smallest number is ", largest)
l1=[90,84,67,52]
smallest=l1[0]
for i in l1:
    if i < smallest:
        smallest=i
print("The smallest number is ",smallest)
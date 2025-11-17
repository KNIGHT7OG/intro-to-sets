sample_list=[1,1,2,2,3,3]
print(sample_list)

num=int(5)
num=str(5)
sample_set=set(sample_list)
print(sample_set)

print(sample_list[0])
try:
    print(sample_set[0])
except:
    print("sets has no indents")
    print("sets are not order")

if 3 in sample_set:
    print("yes im in the set")
else:
    print("no im not in the set")

my_set=set()
print(my_set)
my_set.add(3)# adds
my_set.add(7)
my_set.add(8)
my_set.add(6)
print(sorted(my_set))

my_set.remove(6)#remove
print(my_set)
      
try:
    my_set.remove(4)
except:
    print("can not remove")

my_set.discard(19)

a={1,2,3,4,5}
b={4,5,6,7,8,9}

print("union",a.union(b))
print("intersection",a.intersection(b))
print("difference",a.difference(b))
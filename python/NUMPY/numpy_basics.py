import numpy as np

# l1=[1,2,3,4,5]
# a=np.array(l1)
# print(a)
# #[1 2 3 4 5]
# print(type(a))
# #<class 'numpy.ndarray'>

# a=np.array([1,2,3,4,5])
# print(a)
# #[1 2 3 4 5]

# #method 1
# l1=[20,30,40]
# l2=[4]
# print(l1*l2)
# #[80, 120, 160]

# #method 2
# a=np.array(l1)
# b=np.array(l2)
# print(a*b)
# #[ 80 120 160]

# a=[[30,40,40],[40,30.8,10]]
# arr=np.array(a)
# print(arr)
# #[[30.  40.  40. ]
#  #[40.  30.8 10. ]]

# #rows,colomns
# print(arr.shape)
# #(2, 3)

# #number of nested values
# print(len(arr))
# #2

# #number of elements
# print(np.size(arr))
# #6

# #to return the datatype
# print(arr.dtype)
# #float64

# #conversion of datatype
# print(arr.astype(int))
"""
[[30 40 40]
 [40 30 10]]
 """

#mathematical operations and the functions on array
# a=9
# b=20
# c=np.multiply(a,b)
# print(c)
# #180

# d=np.exp(b)
# print(d)
# #485165195.4097903

# e=np.sqrt(b)
# print(e)
# #4.47213595499958

# f=np.pow(a,b)
# print(f)
#-6289078614652622815

#to add 2 array

# arr1=np.array([30,40,60,20,10])
# arr2=np.array([30,20,10,20,20])
# print(arr1+arr2)
# #[60 60 70 40 30]

# print(np.add(arr1,arr2))
#[60 60 70 40 30]


#to subtract
# print(np.subtract(arr1,arr2))
#[  0  20  50   0 -10]

#to multiply
# print(np.multiply(arr1,arr2))
#[900 800 600 400 200]

#to divide
# print(np.divide(arr1,arr2))
#[1.  2.  6.  1.  0.5]


#to obtain the power 
# arr1=np.array([3,4,6,2,1])
# arr2=np.array([2])
# print(pow(arr1,arr2))
# #[ 9 16 36  4  1]


# #to obtain the square root of the number

# arr1=np.array([9,16,36,4,1])
# print(np.sqrt(arr1))
#[3. 4. 6. 2. 1.]


#combining and splitting of the arrays

# a=[30,40,50]
# b=[5,5,3]
# print(a+b)
#[30, 40, 50, 5, 5, 3]

#to convert to array
# c=np.array(a)
# d=np.array(b)
# print(np.add(c,d))
#[35 45 53]

#concatinate

# arr1=np.array([30,40,50])
# arr2=np.array([5,5,3])
# print(np.concatenate([arr1,arr2]))
#[30 40 50  5  5  3]

#There are 2 types of the axis which is considered in data as ROWS & COLOMNS

# arr1=np.array([[20,30,40],[50,60,70]])
# arr2=np.array([[80,90,10],[20,30,40]])
# print(np.concatenate([arr1,arr2]))
"""
[[20 30 40]
 [50 60 70]
 [80 90 10]
 [20 30 40]]
"""

# print(np.concatenate([arr1,arr2],axis=0))
"""[[20 30 40]
 [50 60 70]
 [80 90 10]
 [20 30 40]]
 """

#method 1
# print(np.hstack([arr1,arr2]))#for horizontal concatenation
"""
[[20 30 40 80 90 10]
 [50 60 70 20 30 40]]
"""
#method 2
# print(np.concatenate([arr1,arr2],axis=1))
"""
[[20 30 40 80 90 10]
 [50 60 70 20 30 40]]
"""

#for vertical concatenation
# print(np.vstack([arr1,arr2]))
"""
[[20 30 40]
 [50 60 70]
 [80 90 10]
 [20 30 40]]
 """
# a=np.array([20,40,30,40,10,20])
# print(np.array_split(a,3))
#[array([20, 40]), array([30, 40]), array([10, 20])]

#ADDING AND REMOVING ELEMENTS IN THE ARRAYS

#1.for 1D array
# a=np.array([20,30,40,50])
# print(np.append(a,80))
#[20 30 40 50 80]

#2.2D array
# a=np.array([[20,30],[40,50]])
# print(np.append(a,80))
#[20 30 40 50 80]

# a=np.array([[20,30],[40,50]])
# print(np.append(a,[80,100]))
#[ 20  30  40  50  80 100]

# a=np.array([20,30,40,50])
# print(np.insert(a,1,70))#array,index,value
#[20 70 30 40 50]

# a=np.array([[20,30],[40,50]])
# print(np.insert(a,1,70))
#[20 70 30 40 50]

# a=np.array([[20,40],[70,80]])
# print(np.insert(a,1,[50],axis=0))#array,index,value
"""
[[20 40]
 [50 50]
 [70 80]]"""

# print(np.insert(a,[1,2],[70],axis=0))#array,index,value
"""
[[20 40]
 [70 70]
 [70 80]
 [70 70]]
"""

# a=np.array([20,30,40,50])
# print(np.delete(a,1))
#[20 40 50]

#search-sort and filter the array

#1D array
# r=np.array([7,8,4,12,9])
# print(np.sort(r))
#[ 4  7  8  9 12]

#2D array
# a=np.array([[7,8,4,12,9],[2,8,5,1,3]])
# print(np.sort(a))
#[[ 4  7  8  9 12]
#  [ 1  2  3  5  8]]

# y=np.array([3,4,1,7,8])
# s=np.where(y%2==0)
# print(s)
#(array([1, 4]),)

#using search-sorted

# m=np.array([1,2,3,4,5])
# ss=np.searchsorted(m,2)
# print(ss)
#1

# j=np.array([20,30,40,50])
# fa=[True,False,True,False]
# new=j[fa]
# print(new)
#[20 40]

# j=np.array([20,30,40,50])
# fa=j>35
# new=j[fa]
# print(new)
#[40 50]

# ar=np.array([2,3,4,5,6])
# fa=ar%2==0
# new_ar=ar[fa]
# print(new_ar)
#[2 4 6]

#AGGREGATING FUNCTIONS IN NUMPY
# a=np.array([20,40,50,60])
# print(np.sum(a))
# #170

# print(np.min(a))#20
# print(np.max(a))#60
# print(np.size(a))#4
# print(np.mean(a))#42.5
# print(np.cumsum(a))#[ 20  60 110 170]
# print(np.cumprod(a))#[     20     800   40000 2400000]

# a=[100,150,199,200,250,130]
# b=[10,50,30,40,30,10]
# price=np.array(a)
# quantity=np.array(b)
# print(price,quantity)
# #[100 150 199 200 250 130] [10 50 30 40 30 10]
# #to print in different line
# print(price,"\n",quantity)
"""
[100 150 199 200 250 130] 
 [10 50 30 40 30 10]
"""
# print(np.sum(price))#1029

# print(np.cumsum([price,quantity]))
#[ 100  250  449  649  899 1029 1039 1089 1119 1159 1189 1199]

#statistical functions in numpy

baked_food=[200,300,150,130,200,280,170,188]
a=np.array(baked_food)
print(a)
#[200 300 150 130 200 280 170 188]
print(np.mean(baked_food))#sum of all the value/number od values
#202.25
print(np.median(baked_food))#194.0
#median :arranging in assending or descending order and middle element will be median
import statistics as stats
print(stats.mode(baked_food))
#200
#to find standard diviation
print(np.std(baked_food))
#55.68157235567257

#variance
print(np.var(baked_food))
3100.4375

#coefficient of co-relation
#answer 1 means inversly proportional relationship
#1 represents proportional relationship
#0 means no relationship
tobacco_consumption=[30,50,10,30,50,40]
deaths=[100,120,70,100,120,112]
print(np.corrcoef([tobacco_consumption]))#1.0
print(np.corrcoef([deaths]))#1.0
print(np.corrcoef([tobacco_consumption,deaths]))
"""
[[1.         0.99015454]
 [0.99015454 1.        ]]
"""

price=[300,100,350,150,200]
sales=[10,20,7,17,3]
print(np.corrcoef([price,sales]))
#[[ 1.         -0.66621445]
#  [-0.66621445  1.        ]]
#it represents as the price increases sales decreases and as the price decreases sales increases



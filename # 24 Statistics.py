# 24 Statistics
import numpy as np
print('numpy:', np.__version__)
print(dir(np))


#Creating numpy array strings
python_list=[1,2,3,4,5]

print('Type: ', type(python_list))
print(python_list)

two_dimensional_list=[[0,1,2], [3,4,5], [6,7,8]]
print(two_dimensional_list)

numpy_array_from_list=np.array(python_list)
print('Type: ',type(numpy_array_from_list))
print(numpy_array_from_list)

numpy_array_from_list2=np.array(python_list, dtype=float)
print(numpy_array_from_list2)

numpy_bool_array=np.array([0,1,-1,0,0], dtype=bool)
print(numpy_bool_array)

two_dimensional_list=[[0,1,2], [3,4,5], [6,7,8]]
numpy_two_dimensional_list = np.array(two_dimensional_list)
print(type(numpy_two_dimensional_list))
print(numpy_two_dimensional_list)

np_to_list= numpy_array_from_list.tolist()
print(type(np_to_list))
print('one dimensional array: ', np_to_list)
print('two dimensional array: ', numpy_two_dimensional_list.tolist())

python_tuple=(1,2,3,4,5)
print(type(python_tuple))
print('python tuple: ', python_tuple)

numpy_array_from_tuple=np.array(python_tuple)
print(type(numpy_array_from_tuple))
print('Numpy array from typle: ', numpy_array_from_tuple)

nums= np.array([1,2,3,4,5])
print(nums)
print('Shape of nums: ', nums.shape)
numpy_two_dimensional_list=np.array([[0,1,2],[3,4,5],[6,7,8]])
print(numpy_two_dimensional_list)
print('Shape of numpy two dimentional list: ',numpy_two_dimensional_list.shape)
three_by_four_array=np.array([[0, 1, 2, 3],
        [4,5,6,7],
        [8,9,10,11]])
print(three_by_four_array)
print('shape of three_by_four_array: ', three_by_four_array.shape)

int_lists = [-3,-2,-1,0,1,2,3]
int_array = np.array(int_lists)
float_array=np.array(int_lists, dtype=float)

print(int_array)
print(int_array.dtype)
print(float_array)
print(float_array.dtype)

numpy_array_from_list=np.array([1,2,3,4,5])
two_dimensional_list=np.array([[0, 1, 2], [3, 4, 5],[6, 7, 8]])

print('The size: ', numpy_array_from_list.size)
print('The size: ', two_dimensional_list.size)

#Mathematical operations

numpy_array_from_list=np.array([1,2,3,4,5])
print('Original array: ', numpy_array_from_list)
ten_plus_original= numpy_array_from_list+10
print(ten_plus_original)

numpy_array_from_list=np.array([1,2,3,4,5])
print('Original array: ', numpy_array_from_list)
ten_minus_original=numpy_array_from_list-10
print(ten_minus_original)

numpy_array_from_list=np.array([1,2,3,4,5])
print('Original array: ', numpy_array_from_list)
ten_times_original=numpy_array_from_list*10
print(ten_times_original)

numpy_array_from_list=np.array([1,2,3,4,5])
print('Original array: ', numpy_array_from_list)
ten_divided_original=numpy_array_from_list/10
print(ten_divided_original)

numpy_array_from_list=np.array([1,2,3,4,5])
print('Original array: ', numpy_array_from_list)
modulus_from_original=numpy_array_from_list%3
print(modulus_from_original)

numpy_array_from_list=np.array([1,2,3,4,5])
print('Original array: ', numpy_array_from_list)
floor_division_original=numpy_array_from_list//10
print(floor_division_original)

numpy_array_from_list=np.array([1,2,3,4,5])
print('Original array: ',numpy_array_from_list)
exp_from_original=numpy_array_from_list**2
print(exp_from_original)

#Checking data types & Convertions
numpy_int_arr=np.array([1,2,3,4])
numpy_float_array=np.array([1.1,2.0,3.2])
numpy_bool_array=np.array([-3,-2,-1,0,1,2,3], dtype='bool')

print(numpy_int_arr.dtype)
print(numpy_float_array.dtype)
print(numpy_bool_array.dtype)

numpy_int_arr=np.array([1,2,3,4], dtype='float')
print(numpy_int_arr)

numpy_float_array=np.array([1.,2.,3.,4.], dtype='int')
print(numpy_float_array)

np.array([-3,-2,-1,0,1,2,3], dtype='bool')

numpy_float_list = numpy_float_array.astype('int').astype('str')
print(numpy_float_list)


#Multi-dimensional Arrays
two_dimensional_array=np.array([(1,2,3),(4,5,6),(7,8,9)])
print(type(two_dimensional_array))
print(two_dimensional_array)
print('Shape: ', two_dimensional_array.shape)
print('Size: ',two_dimensional_array.size)
print('Data type: ', two_dimensional_array.dtype)

#Getting items from a numpy array
two_dimensional_array=np.array([(1,2,3),(4,5,6),(7,8,9)])
first_row=two_dimensional_array[0]
second_row=two_dimensional_array[1]
third_row=two_dimensional_array[2]
print('First row: ', first_row)
print('Second row: ', second_row)
print('Third row: ', third_row)


first_column=two_dimensional_array[:,0]
second_column=two_dimensional_array[:,1]
third_column=two_dimensional_array[:,2]
print('First column: ', first_column)
print('Second column: ',second_column)
print('Third column: ', third_column)
print(two_dimensional_array)

#Slicing Numpy array
two_dimension_array = np.array([[1,2,3],[4,5,6], [7,8,9]])
first_two_rows_and_columns=two_dimensional_array[0:2,0:2]
print(first_two_rows_and_columns)

print(two_dimension_array[::]) # display the array without changing it
two_dimension_array = np.array([[1,2,3],[4,5,6], [7,8,9]])
print(two_dimensional_array[::-1,::-1]) # reverse positions

#How to represent missing values and substitute them
print(two_dimensional_array)
two_dimensional_array[1,1]=55
two_dimensional_array[1,2]=44
print(two_dimensional_array)

# Numpy Zeroes
# numpy.zeros(shape, dtype=float, order='C')
numpy_zeroes = np.zeros((3,3),dtype=int,order='C')
print(numpy_zeroes)

numpy_ones=np.ones((3,3),dtype=int,order='C')
print(numpy_ones)

twoes=numpy_ones*2

#reshape
first_shape= np.array([(1,2,3),(4,5,6)]) #3 rows, 3 columns
print(first_shape)
reshape=first_shape.reshape(3,2) #3 rows, 2 columns
print(reshape)

flattened= reshape.flatten()

#Horizontal stack
np_list_one=np.array([1,2,3])
np_list_two=np.array([4,5,6])
print(np_list_one+np_list_two)
print('Horizontal Append: ', np.hstack((np_list_one, np_list_two)))
print('Vertical Append: ', np.vstack((np_list_one,np_list_two)))

#Random number
random_float=np.random.random()
print(random_float)

random_floats=np.random.random(5)# Generate a random float  number
print(random_floats)

random_ints_1=np.random.randint(0,10, size=4)# Generating a random integers between 2 and 11, and creating a one row array
print(random_ints_1)

random_ints_3x3=np.random.randint(1,10, size=(3,3))
print(random_ints_3x3)

#Generating Random Numbers
# np.random.normal(mu/mean, sigma/standard deviation, size)
normal_array=np.random.normal(79,15,80)
print(normal_array)

##Numpy and Statistics##

import matplotlib.pyplot as plt
import seaborn as sns
sns.set_theme()
plt.hist(normal_array, color='grey',bins=50)

four_by_four_array = np.matrix(np.ones((4,4), dtype=float))
print(four_by_four_array)

np.asarray(four_by_four_array)[2]=2
print(four_by_four_array)

#Numpy.arrange()
lst=range(0,11,2)
print(lst)
for l in lst: 
    print(l)

whole_numbers=np.arange(0,20,1) #(start, stop, step)
print(whole_numbers)

natural_numbers=np.arange(1,20,1)
print(natural_numbers)

odd_numbers=np.arange(1,20,2)
print(odd_numbers)

even_numbers=np.arange(2,20,2)
print(even_numbers)

#Creating sequences

# numpy.linspace()
# numpy.logspace() in Python with Example
# For instance, it can be used to create 10 values from 1 to 5 evenly spaced.
np.linspace(1.0,5.0,num=10)

# not to include the last value in the interval
np.linspace(1.0,5.0, num=5, endpoint=False)

# LogSpace returns even spaced numbers on a log scale. Logspace has the same parameters as np.linspace.
# numpy.logspace(start, stop, num, endpoint)
np.logspace(2,4.0,num=4)

# to check the size of an array
x =np.array([1,2,3], dtype=np.complex128)
x.itemsize
np_list=np.array([1,2,3],[4,5,6])
print('First row: ', np_list[0])
print('Second row: ', np_list[1])

print('First column: ', np_list[:,0])
print('Second column: ', np_list[:,1])
print('Third column:', np_list_two[:,2])

#Numpy Statistical Functions with Example

np_normal_dis = np.random.normal(5, 0.5, 100)
np_normal_dis
## min, max, mean, median, sd
print('min: ', np_normal_dis.min())
print('max: ', np_normal_dis.max())
print('mean: ',np_normal_dis.mean())
print('median: ', np.median(np_normal_dis))
print('sd: ', np_normal_dis.std())

print(two_dimension_array)
print('Column with minium value:', np.amin(two_dimension_array, axis=0))
print('Column with maximum value:', np.amax(two_dimension_array, axis=0))
print('===Row===')
print('Row with minimum value:', np.amin(two_dimension_array, axis=1))
print('Row with maximum value:', np.amax(two_dimension_array, axis=1))

#Repeating sequences in numpy
a= [1,2,3]

# Repeat whole of 'a' two times
print('Tile: ', np.tile(a,2))
#Tile:    [1 2 3 1 2 3]

# Repeat each element of 'a' two times
print('Repeat: ', np.repeat(a,2))
#Repeat:  [1 1 2 2 3 3]


#Generating Random Numbers
one_random_num= np.random.random()
one_random_in=np.random.randint(1,10) 
print(one_random_num)

# Random numbers between [0,1) of shape 2,3
r =np.random.random(size=(2,3))
print(r)

print(np.random.choice(['a', 'e', 'i', 'o', 'u'], size=10))

# Random numbers between [0, 1] of shape 2, 2
rand=np.random.rand(2,2)
print(rand)

# Random integers between [0, 10) of shape 2,5
rand_int=np.random.randint(0,10, size=[5,3])
print(rand_int)

from scipy import stats
np_normal_dis=np.random.normal(5,0.5,1000)

print('min: ', np.min(np_normal_dis))
print('max: ', np.max(np_normal_dis))
print('mean: ', np.mean(np_normal_dis))
print('median: ', np.median(np_normal_dis))
print('standard deviation: ', np.std(np_normal_dis))

plt.hist(np_normal_dis, color='grey', bins=21)
plt.show()

##Linear Algebra##

# Dot product: product of two arrays
f =np.array([1,2,3])
g =np.array([4,5,6])
np.dot(f,g) # 1*4 + 2*5 + 3*6 = 32

h=[[1,2],[3,4]]
i=[[5,6],[7,8]]
np.matmul(h,i)

## Determinant 2*2 matrix
### 5*8-7*6np.linalg.det(i)
np.linalg.det(i)

z=np.zeros((8,8))
z[1::2,::2]=1
z[::2,1::2]=1
print(z)

new_list=[x+2 for x in range(2,11)]
print(new_list)


# line graph

temp=np.array([1,2,3,4,5])
pressure= temp*2+5

plt.plot(temp,pressure)
plt.xlabel('Temperature in ºC')
plt.ylabel('Pressure in atm')
plt.title('Temperature vs Pressure')
plt.xticks(np.arange(0,6,step=0.5))
plt.show()

#Gaussian Distribution(bell curve)

mu=28 #mean
sigma=15 #standard deviation
samples=10000

x=np.random.normal(mu,sigma,samples)
ax=sns.distplot(x);
ax.set(xlabel='x', ylabel='y')
plt.show()
import numpy as np # importing packages
import random
import pandas as pd

from ucimlrepo import fetch_ucirepo 
import matplotlib.pyplot as plt

'''The following is a workaround for the SSL certificate issue UC Irvine has been having.'''
import ssl
# Ignore ssl certificate verification
ssl._create_default_https_context = ssl._create_unverified_context

def initial_weights(size: type=int):
    random_weights_list = [] #creating our list

    for i in range(0,size): # add a random number to our list for each property
        random_weights_list.append(random.uniform(-1,1))

    random_weights_vector = np.array(random_weights_list) # turning our list into a numpy array

    return random_weights_vector # returning the array

def perceptron_evalutation(data, weights, bias):
    value = 0 # initializing variable
    evaluation = np.dot(data,weights) + bias # running the perceptron evaluation algorithm

    # setting our output to -1 or 1 depending on the evaluation.
    if evaluation >= 0: 
        value = 1.0

    else:
        value = -1.0

    return value # returning 1 or -1.

def perceptron_weights_update(weights, bias, data, evaluation, learning_rate):
    sign = 0 # initializing variables
    incorrectness = 0

    # altering sign and incorrectness variables if the evaluation is wrong.
    if data[1] == 1.0 and evaluation == -1.0:
        sign = 1
        incorrectness = 1

    elif data[1] == -1.0 and evaluation == 1.0:
        sign = -1
        incorrectness = 1
    
    weights = weights + ((sign)*(learning_rate)*data[0])
    bias = bias + (sign)*(learning_rate)

    return weights, bias, incorrectness

def perceptron_train(data_set, learning_rate, cycles):
    
    sample_properties = data_set[0][0] # picking an arbitrary properties vector
    number_of_variables =  np.shape(sample_properties)[0] # finding the length of that vector

    weights = initial_weights(number_of_variables) # initializing random weights
    bias = 0.0 # initial bias is zero.

    mistakes = [] # initializing our mistakes list

    for i in range(cycles): # programming each cycle
        mistakes_this_cycle = 0 # as it says 
        for data_point in data_set: # for each data point in our set

            eval = perceptron_evalutation(data_point[0], weights, bias) # run the evaluation function

            update = perceptron_weights_update(weights, bias, data_point, eval, learning_rate) # run the update function

            weights = update[0]
            bias = update[1]
            mistakes_this_cycle = mistakes_this_cycle + update[2]
        mistakes.append(mistakes_this_cycle)

    return weights, bias, mistakes

'''Getting Data: The part immediately below is the only part we ever need to change.'''

# fetch dataset 
iris = fetch_ucirepo(id=53) 
  
# data (as pandas dataframes) 
X = iris.data.features 
y = iris.data.targets 

# turning the dataframes into numpy arrays
features = X.to_numpy()
labels = y.to_numpy()

# relabeling setosas as 1, versicolors as -1, virginicas as 0
labels[labels == "Iris-setosa"] = 1
labels[labels == "Iris-versicolor"] = -1
labels[labels == "Iris-virginica"] = 0

#initializing lists
perceptron_input_data_unsorted = []
perceptron_input_data_sorted = []

for i in range(np.shape(features)[0]): # indexing for each vector of data.
    # creating a list with two elements, the first is our data vector, the second is a float of our label
    perceptron_input_data_unsorted.append([features[i,:], float(labels[i,0])]) 

for point in perceptron_input_data_unsorted: # looking at each element in the list
    if point[1] == 0.0: # if the label is 0 (virginica), then don't do anything.
        continue
    else: # if the label is not zero, add this list element to our sorted list.
        perceptron_input_data_sorted.append(point)


'''Running the Perceptron trainer and plotting outputs.'''
# running our perceptron trainer with this data
output = perceptron_train(perceptron_input_data_sorted,0.001,30) 

# splitting our output
final_weights = output[0]
final_bias = output[1]
mistakes = output[2]

# printing final weights and bias 
print(final_weights)
print(final_bias)

# plotting mistakes
plt.plot(mistakes)
plt.ylabel('Mistakes/Cycle')
plt.show()


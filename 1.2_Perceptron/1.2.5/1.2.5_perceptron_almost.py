import numpy as np # importing packages
import random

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

# testing 
weights = np.array([1,-1,0])
bias = 1.0
data = [np.array([1,2,1]), 1]
evaluation = -1.0
learning_rate = 0.01 #keep this low
print(perceptron_weights_update(weights, bias, data, evaluation, learning_rate))


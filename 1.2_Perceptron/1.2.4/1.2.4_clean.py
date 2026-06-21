from ucimlrepo import fetch_ucirepo 

import pandas as pd # always do this when working with data.
import numpy as np

'''The following is a workaround for the SSL certificate issue UC Irvine has been having.'''
import ssl
# Ignore ssl certificate verification
ssl._create_default_https_context = ssl._create_unverified_context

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

print(perceptron_input_data_sorted) # print output.
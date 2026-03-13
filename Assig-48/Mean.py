"""
1.Write a Python program that calculates the mean of a dataset using NumPay for the following values
[6,7,8,9,10,11,12]
"""

import numpy as np

def main():

    #Dataset
    Data=[6,7,8,9,10,11,12]

    # convert dataset into Numpay

    arr=np.array(Data)
    
    #calculates the mean of a dataset
    Mean_data=np.mean(arr)

    print("Average of dataset:",Mean_data)




if __name__ == "__main__":
    main()
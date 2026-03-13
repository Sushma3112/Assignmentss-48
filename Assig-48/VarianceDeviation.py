"""
2.Write a Python program that calculates the variance and standard deviation of the dataset 
[6,7,8,9,10,11,12] 
"""
import numpy as np
import math 
def main():
   #Dataset
    Data=[6,7,8,9,10,11,12]

    # convert dataset into Numpay

    arr=np.array(Data)
    
    #calculates the mean of a dataset
    Mean_data=np.mean(arr)

    print("Average of dataset:",Mean_data)

    #calculates the squre of deviation
    deviation=(Data-Mean_data)**2
    print("Deviation:", deviation)

    # Sum of deviation
    sum_deviation = np.sum(deviation)
    print("Sum of deviation:",sum_deviation)
   
   # Step 3: Variance
    variance = sum_deviation / len(Data)

    print("variance:",variance)

    # Square of deviation
    deviation_R=(Data-Mean_data)
    std_deviation = math.sqrt(deviation_R)
    print("standard deviation:",std_deviation)
   




if __name__ == "__main__":
    main()


"""
4 Write a Python program to calculate the Euclidean distance between two points before 
and after feature scaling 
and explain the difference in results

"""
from sklearn.preprocessing import StandardScaler
import math

def main():
    data=[[25,20000],[30,40000],[35,80000]]

    #point

    P1 = data[0]
    P2 = data[1]
    # Euclidean distance before scaling
    dist_before = math.sqrt((P1[0] - P2[0]) ** 2 + (P1[1] - P2[1]) ** 2)

    # Feature Scaling
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(data)

    sp1=scaled_data[0]
    sp2=scaled_data[1]

    dist_after=math.sqrt((sp1[0]-sp1[0])**2 + (sp2[1]-sp2[1])**2)

    print("Distance before scaling:", dist_before)
    print("Distance after scaling:", dist_after)



if __name__ == "__main__":
    main()
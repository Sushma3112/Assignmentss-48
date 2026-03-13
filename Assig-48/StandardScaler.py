"""
3.Write a Python program using StandardScaler to perform feature scaling on the following dataset.

[[25,20000],
 [30,40000],
 [35,80000]
]
Print the scaled dataset
"""
from sklearn.preprocessing import StandardScaler


def main():
    Data=[[25,20000],[30,40000],[35,80000]]

    
    # Create Scaler Object
    scaler=StandardScaler()
    scaled_data=scaler.fit_transform(Data)
    print("Scaled Dataset:")
    print(scaled_data)
if __name__ == "__main__":
    main()
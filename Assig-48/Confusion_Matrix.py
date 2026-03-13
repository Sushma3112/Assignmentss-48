"""
8.Write a Python program that calculates TP,TN,FP,FN for the following arrays:
actual = [1,1,1,1,0,0,0,0]
predicted = [1,1,0,1,0,1,0,0]
"""

def main():
    actual = [1,1,1,1,0,0,0,0]
    predicted = [1,1,0,1,0,1,0,0]

    #positive=1
   # negative=0
    TP = TN = FP = FN = 0

    for a,p in zip(actual,predicted):
        # TP actual 1 predicted 1
        if a == 1 and p==1:
            TP =TP+1
       
        # TN actual 0 predicted 0
        elif a== 0 and p==0:
            TN=TN+1
        
        # FP actual 0 predicted 1
        elif a== 0 and p==1:
            FP=FP + 1
           
        # FN actual 1 predicted 0
        elif a==1 and p==0:
            FN=FN +1
            

    print("TP =",TP)
    print("TN =",TN)
    print("FP =",FP)
    print("FN =",FN)

if __name__ == "__main__":
    main()
"""
9. Write a program using scikit-learn to generate a classification report for the following data
actual=[1,1,1,1,0,0,0,0]
predicted=[1,1,0,1,0,1,0,0]
Display the complete classification report including precision ,recall,F1-score,and support
"""

def main():
    actual=[1,1,1,1,0,0,0,0]
    predicted=[1,1,0,1,0,1,0,0]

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

    Precision=TP/(TP+FP)
    print("Precision:",Precision)

    # Recall
    Recall=TP/(TP+FN)  
    print("Recall:",Recall) 

    #F1-score
    F1_score= 2*(Precision * Recall)/(Precision + Recall)
    print("F1-score:",F1_score)

    # Calculate accuracy
    #
    #Accuracy = (TP + TN)/ Total Samples
    Accuracy = (TP + TN)/ 8
    print("Accuracy is:",Accuracy)

    #support
    #Support means the Total number of actual occurrences of each class in the dataset.
    #class 1 appeares 4 times
    #class 0 appeares 4 times

     #Support for class 1: 4
    

if __name__ == "__main__":
    main()
def main():

    
    Again = "Y"
    while Again == "Y":


        while True:   
                try:
            

                    CuttingSpeed = float(input("What is the value of your machine cutting speed? "))

                    WorkingDiameter = float(input("What is your machine cutting diameter? "))
        
                except ValueError:
                    print("Sorry, you need to enter a valid number")

                else:
                     break

    

        

        if CuttingSpeed <= 0 or WorkingDiameter <= 0:
            print("Invalid number of Cutting Speed or Working Diameter")
        
        else:
            SpindleSpeed = (CuttingSpeed * 1000) / (3.14159 * WorkingDiameter)
            print(f"Your machine spindle speed is {SpindleSpeed:.2f} RPM")

        
        Again = input("Would you like to calculate again? (Y/N): ")
        
        if Again != "Y" and Again != "N":
            print("Wrong input, please enter Y or N: ").upper
        


    
    print("Thank you for using the spindle speed calculator!")



main()
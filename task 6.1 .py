#BMI 6.1
weight  = int(input("Weight (kgs): "))
height = float(input("Height(m): "))



if height==0:
    print("Invalid Height")
else:
    bmi =  weight/(height*2)
    if bmi<18.5 :
        print(f"{bmi:,.1f} Underweight")
    elif 18.5<=bmi<=24.9 :
        print(f"{bmi:,.1f} Normal")
    elif 25<=bmi<=29.9:
         print(f"{bmi:,.1f} Overweight ")
    else:
        print(f"{obese}")
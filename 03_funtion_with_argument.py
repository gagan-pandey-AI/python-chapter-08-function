def goodday(name , ending): # yaha pae basically ek function ko " ending " use karna hota hai to hum ending function ka use karte  hai 
    print("good day, " +  name)# if we want to print this greetings with their name we use the external name with the funtions
    print("have a nice day for you, you are continuing good in yours day")
    print(ending)
    
goodday(" Gagan pandey" , "thank you")
goodday("udit",  "thank you")  # agar hum chahte hai  ki kuchh print karna first or last me to ye funtion use kiya  ja sakta hai 

goodday("name ", " look")










def goodday(name , ending): # yaha pae basically ek function ko " ending " use karna hota hai to hum ending function ka use karte  hai 
    print("good day, " +  name)# if we want to print this greetings with their name we use the external name with the funtions
    print("have a nice day for you, you are continuing good in yours day")
    print(ending)
    return " done" # return funtion use hota hai jisse kisi bhi value ko hum log kisi ek particular ko return karke de sake 


    
a = goodday(" Gagan pandey" , "thank you")
print(a)

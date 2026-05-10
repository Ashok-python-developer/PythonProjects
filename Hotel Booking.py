import datetime as d
import random as rand
n=d.datetime.now()
letters=['A','B','C','D','E']
print("\t\t\twelcome to Hoildays in Hyatt Hotels\t\t\t\n")
print("\n")
#option Variables:
about=1
booking=2
cust=3
addPac=4


print("1.About\t\t2.Booking Hotel\t\t3.Customer Details\t4.Additional packages\n")
#ValueError for invalid errors.
option=None
try:
    option=int(input("Select your option:"))   
    
except ValueError:
    print("Don't enter the Alphabets")


if option is not None:
    #if option 1(About) is choosed.
    if option ==about:
        print("\nHyatt Hotels corporation is a global luxury hotel company headquartered in chicago,USA")
        print("Founded in 1957 by Jay Pritzker")
        print("Operates 1,300+ Hotels in 70+ Countries WorldWide.\n")
        print("⭐ Specialities of Hyatt Hotels\n")
        print("""🛏️ 1. Luxury & Comfort
*Spacious rooms with premium beds (Hyatt Grand Bed)
*Modern interiors with elegant design
*High-end suites & villas in luxury brands\n""")
        print("""🍽️ 2. World-Class Dining
*Multiple restaurants with Indian + international cuisines
*24/7 food service in many properties
*Fine dining, buffets, and themed restaurants\n""")
        print("""🏢 3. Business & Events Facilities
*Large conference halls and meeting spaces
Ideal for:
*Corporate meetings
*Weddings
*International events\n""")
        print("""🧘 4. Premium Amenities
*Swimming pools 🏊
*Spa & wellness centers
*Fitness gyms
*Concierge services\n""")
        print("""🌍 5. Different Brands (for all budgets)
*Hyatt is not just one type of hotel—it has many categories:
*Park Hyatt → Ultra luxury
*Grand Hyatt → Luxury + large hotels
*Hyatt Regency → Business + premium
*Hyatt Place → Mid-range
*Hyatt House → Long stays\n""")


#if option 2(Booking Hotel) is choosed.
    elif option==booking:
         states={
             "state1":{
                 "TamilNadu":{
                     "District":{
                         "Chennai":"Annai Salai, Teynampet, Chennai-6000018"}},
             },
             
                 "state2":{
                     "Kerala":{
                     "District":{
                         "Ernakulam":"Bolgatty Island, Kochi, Kerala",
                         "Thiruvanathapuram":"Statue Road, Trivandrum, Kerala",
                         "Thrissur":"Civil Lines Road, Thrissur, Kerala"}},
             },
                 "state3":{
                     "Andhra Pradesh":{
                     "District":{
                         "Visakhapatnam":"Sagar Nagar, Near Beach Road"}},
             },
                 "state4":{"Karnataka":{
                     "District":{
                         "Bengaluru Urban1":"MG Raod, Bengaluru",
                         "Bengaluru Urban2":"Whitefield, Bengaluru",
                         "Bengaluru Urban3":"Marathahalli ORR, Bengaluru",
                         "Vijayanagara":"Vidyanagar Township, Hampi"}}
                 }}
         print("TamilNadu\t\tKerala\t\tAndhra Pradesh\t\tKarnataka")

    ##user location input
         #TamilNadu
         loc=input("\nEnter your location:")
         if loc in states["state1"].keys():
             print("\nAvailable Locations:")
             for i in states["state1"][loc]["District"].keys():
                 print(i)
             district=input("\nDistrict:")
             if district in states["state1"][loc]["District"].keys():
                 val=states["state1"][loc]["District"][district]
                 print("\nHotel Location:",val)
                 print("\n\t\tCustomer Details:\t\t\n")
                 #customer details
                 name=input("Name:")
                 age=input("Age:")
                 phone=input("Phone Number:")
                 address=input("Address:")
                 aadhaar=input("Aadhaar:")
                 totalPerson=input("No. of person stay:")
                 #creating customer details file
                 with open("Customer Details.txt","w") as f:
                     f.write(name+",")
                     f.write(age+",")
                     f.write(phone+",")
                     f.write(address+",")
                     f.write(aadhaar+",")
                     f.write(totalPerson+",")
                 print("\n\t\tRoom Details\t\t\n")
                 #room details
                 roomType=input("Room Type(Ac/Non-Ac/Delux/Super Delux/Honeymoon Suit):")
                 totalRooms=input("No. of Rooms:")
                 food=input("Food Preferable(Veg/Non-Veg):")
                 activity=input("Activities(Dance/DJ/Drink):")
                 booking=input("\n✅Can I book the room for you\n(Yes/No):")
                 roomlist=[]
                 for i in range(int(totalRooms)):
                     letter=rand.choice(letters)
                     roomNum=rand.randint(1,10)
                     booked=(str(letter)+str(roomNum))
                     roomlist.append(booked)
                     
                 #creating room details file
                 with open("Room Details.txt","w") as f:
                     f.write(roomType+",")
                     f.write(totalRooms+",")
                     f.write(food+",")
                     f.write(activity+",")
                     for i in roomlist:
                         f.write(i+",")
                 with open("All.txt","a") as f:
                     f.write(name+",")
                     f.write(age+",")
                     f.write(phone+",")
                     f.write(address+",")
                     f.write(aadhaar+",")
                     f.write(totalPerson+",")
                     f.write(roomType+",")
                     f.write(totalRooms+",")
                     f.write(food+",")
                     f.write(activity+",")
                     for i in roomlist:
                         f.write(i+",")
                     f.write("\n")
                     
                 if booking=="Yes" or booking=="yes":
                     print("\n\t\tRoom Booked\t\t",n)
                     #displaying the room details file
                     with open("Room Details.txt","r") as f:
                         for line in f:
                             roomType,totalRooms,food,activity,room1,room2,room3,*extra=line.strip().split(",")
                             print("\nRoom Details:")
                             print("Room Type:",roomType)
                             print("No.of Rooms:",totalRooms)
                             print("Food prefered:",food)
                             print("Activities:",activity)
                             print("Room no:",room1)
                             print("Room no:",room2)
                             print("Room no:",room3)
                         print("\n\t\tThank you\t\t")
                         print("\t\tVisit Again\t\t\n")
                 else:
                     print("\n\t\tThank you\t\t")
                     print("\t\tVisit Again\t\t\n")
             else:
                 print("Don,t enter numbers are Invalid district...")
         #Kerala
         elif loc in states["state2"].keys():
             print("\nAvailable Locations:")
             for i in states["state2"][loc]["District"].keys():
                 print(i)
             district=input("\nDistrict:")
             if district in states["state2"][loc]["District"].keys():
                 val=states["state2"][loc]["District"][district]
                 print("\nHotel Location:",val)
                 print("\n\t\tCustomer Details:\t\t\n")
                 #customer details
                 name=input("Name:")
                 age=input("Age:")
                 phone=input("Phone Number:")
                 address=input("Address:")
                 aadhaar=input("Aadhaar:")
                 totalPerson=input("No. of person stay:")
                 #creating customer details file
                 with open("Customer Details.txt","w") as f:
                     f.write(name+",")
                     f.write(age+",")
                     f.write(phone+",")
                     f.write(address+",")
                     f.write(aadhaar+",")
                     f.write(totalPerson+",")
                 print("\n\t\tRoom Details\t\t\n")
                 #room details
                 roomType=input("Room Type(Ac/Non-Ac/Delux/Super Delux/Honeymoon Suit):")
                 totalRooms=input("No. of Rooms:")
                 food=input("Food Preferable(Veg/Non-Veg):")
                 activity=input("Activities(Dance/DJ/Drink):")
                 booking=input("\n✅Can I book the room for you\n(Yes/No):")
                 roomlist=[]
                 for i in range(int(totalRooms)):
                     letter=rand.choice(letters)
                     roomNum=rand.randint(1,10)
                     booked=(str(letter)+str(roomNum))
                     roomlist.append(booked)
                     
                 #creating room details file
                 with open("Room Details.txt","w") as f:
                     f.write(roomType+",")
                     f.write(totalRooms+",")
                     f.write(food+",")
                     f.write(activity+",")
                     for i in roomlist:
                         f.write(i+",")
                 with open("All.txt","a") as f:
                     f.write(name+",")
                     f.write(age+",")
                     f.write(phone+",")
                     f.write(address+",")
                     f.write(aadhaar+",")
                     f.write(totalPerson+",")
                     f.write(roomType+",")
                     f.write(totalRooms+",")
                     f.write(food+",")
                     f.write(activity+",")
                     for i in roomlist:
                         f.write(i+",")
                     f.write("\n")                     
                 if booking=="Yes" or booking=="yes":
                     print("\n\t\tRoom Booked\t\t",n)
                     #displaying the room details file
                     with open("Room Details.txt","r") as f:
                         for line in f:
                             roomType,totalRooms,food,activity,room1,room2,room3,*extra=line.strip().split(",")
                             print("\nRoom Details:")
                             print("Room Type:",roomType)
                             print("No.of Rooms:",totalRooms)
                             print("Food prefered:",food)
                             print("Activities:",activity)
                             print("Room no:",room1)
                             print("Room no:",room2)
                             print("Room no:",room3)
                         print("\n\t\tThank you\t\t")
                         print("\t\tVisit Again\t\t\n")
                 else:
                     print("\n\t\tThank you\t\t")
                     print("\t\tVisit Again\t\t\n")
             else:
                 print("Don,t enter numbers are Invalid district...")
         #Andhra Pradesh
         elif loc in states["state3"].keys():
             print("\nAvailable Locations:")
             for i in states["state3"][loc]["District"].keys():
                 print(i)
             district=input("\nDistrict:")
             if district in states["state3"][loc]["District"].keys():
                 val=states["state3"][loc]["District"][district]
                 print("\nHotel Location:",val)
                 print("\n\t\tCustomer Details:\t\t\n")
                 #customer details
                 name=input("Name:")
                 age=input("Age:")
                 phone=input("Phone Number:")
                 address=input("Address:")
                 aadhaar=input("Aadhaar:")
                 totalPerson=input("No. of person stay:")
                 #creating customer details file
                 with open("Customer Details.txt","w") as f:
                     f.write(name+",")
                     f.write(age+",")
                     f.write(phone+",")
                     f.write(address+",")
                     f.write(aadhaar+",")
                     f.write(totalPerson+",")
                 print("\n\t\tRoom Details\t\t\n")
                 #room details
                 roomType=input("Room Type(Ac/Non-Ac/Delux/Super Delux/Honeymoon Suit):")
                 totalRooms=input("No. of Rooms:")
                 food=input("Food Preferable(Veg/Non-Veg):")
                 activity=input("Activities(Dance/DJ/Drink):")
                 booking=input("\n✅Can I book the room for you\n(Yes/No):")
                 roomlist=[]
                 for i in range(int(totalRooms)):
                     letter=rand.choice(letters)
                     roomNum=rand.randint(1,10)
                     booked=(str(letter)+str(roomNum))
                     roomlist.append(booked)
                     
                 #creating room details file
                 with open("Room Details.txt","w") as f:
                     f.write(roomType+",")
                     f.write(totalRooms+",")
                     f.write(food+",")
                     f.write(activity+",")
                     for i in roomlist:
                         f.write(i+",")
    
                 with open("All.txt","a") as f:
                     f.write(name+",")
                     f.write(age+",")
                     f.write(phone+",")
                     f.write(address+",")
                     f.write(aadhaar+",")
                     f.write(totalPerson+",")
                     f.write(roomType+",")
                     f.write(totalRooms+",")
                     f.write(food+",")
                     f.write(activity+",")
                     for i in roomlist:
                         f.write(i+",")
                     f.write("\n")
                     
                 if booking=="Yes" or booking=="yes":
                     print("\n\t\tRoom Booked\t\t",n)
                     #displaying the room details file
                     with open("Room Details.txt","r") as f:
                         for line in f:
                             roomType,totalRooms,food,activity,room1,room2,room3,*extra=line.strip().split(",")
                             print("\nRoom Details:")
                             print("Room Type:",roomType)
                             print("No.of Rooms:",totalRooms)
                             print("Food prefered:",food)
                             print("Activities:",activity)
                             print("Room no:",room1)
                             print("Room no:",room2)
                             print("Room no:",room3)
                         print("\n\t\tThank you\t\t")
                         print("\t\tVisit Again\t\t\n")
                 else:
                     print("\n\t\tThank you\t\t")
                     print("\t\tVisit Again\t\t\n")
             else:
                 print("Don,t enter numbers are Invalid district...")
         #Karnataka
         elif loc in states["state4"].keys():
             print("\nAvailable Locations:")
             for i in states["state4"][loc]["District"].keys():
                 print(i)
             district=input("\nDistrict:")
             if district in states["state4"][loc]["District"].keys():
                 val=states["state4"][loc]["District"][district]
                 print("\nHotel Location:",val)
                 print("\n\t\tCustomer Details:\t\t\n")
                 #customer details
                 name=input("Name:")
                 age=input("Age:")
                 phone=input("Phone Number:")
                 address=input("Address:")
                 aadhaar=input("Aadhaar:")
                 totalPerson=input("No. of person stay:")
                 #creating customer details file
                 with open("Customer Details.txt","w") as f:
                     f.write(name+",")
                     f.write(age+",")
                     f.write(phone+",")
                     f.write(address+",")
                     f.write(aadhaar+",")
                     f.write(totalPerson+",")
                 print("\n\t\tRoom Details\t\t\n")
                 #room details
                 roomType=input("Room Type(Ac/Non-Ac/Delux/Super Delux/Honeymoon Suit):")
                 totalRooms=input("No. of Rooms:")
                 food=input("Food Preferable(Veg/Non-Veg):")
                 activity=input("Activities(Dance/DJ/Drink):")
                 booking=input("\n✅Can I book the room for you\n(Yes/No):")
                 roomlist=[]
                 for i in range(int(totalRooms)):
                     letter=rand.choice(letters)
                     roomNum=rand.randint(1,10)
                     booked=(str(letter)+str(roomNum))
                     roomlist.append(booked)
                     
                 #creating room details file
                 with open("Room Details.txt","w") as f:
                     f.write(roomType+",")
                     f.write(totalRooms+",")
                     f.write(food+",")
                     f.write(activity+",")
                     for i in roomlist:
                         f.write(i+",")
                 with open("All.txt","a") as f:
                     f.write(name+",")
                     f.write(age+",")
                     f.write(phone+",")
                     f.write(address+",")
                     f.write(aadhaar+",")
                     f.write(totalPerson+",")
                     f.write(roomType+",")
                     f.write(totalRooms+",")
                     f.write(food+",")
                     f.write(activity+",")
                     for i in roomlist:
                         f.write(i+",")
                     f.write("\n")
                     
                 if booking=="Yes" or booking=="yes":
                     print("\n\t\tRoom Booked\t\t",n)
                     #displaying the room details file
                     with open("Room Details.txt","r") as f:
                         for line in f:
                             roomType,totalRooms,food,activity,room1,room2,room3,*extra=line.strip().split(",")
                             print("\nRoom Details:")
                             print("Room Type:",roomType)
                             print("No.of Rooms:",totalRooms)
                             print("Food prefered:",food)
                             print("Activities:",activity)
                             print("Room no:",room1)
                             print("Room no:",room2)
                             print("Room no:",room3)
                             
                         print("\n\t\tThank you\t\t")
                         print("\t\tVisit Again\t\t\n")
                 else:
                     print("\n\t\tThank you\t\t")
                     print("\t\tVisit Again\t\t\n")   
             else:
                 print("Don,t enter numbers are Invalid district...")
         else:
             print("Don,t enter numbers are Invalid district...")
#if option 3(customer details) is choosed
    elif option==cust:
        newAadhar=input("Enter your Aadhaar number:")
        with open("All.txt","r") as f:
            for i in f:
                name,age,phone,address,aadhaar,totalPerson,roomType,totalRooms,food,activity,room1,room2,room3,*extra=i.strip().split(",")
            if newAadhar==aadhaar:
                print("\nCustomer Details:")
                print("Name:",name)
                print("Age:",age)
                print("Phone Number:",phone)
                print("Address:",address)
                print("Aadhaar:",aadhaar)
                print("No. of person stay:",totalPerson)
                print("\nRoom Details:")
                print("Room Type:",roomType)
                print("No.of Rooms:",totalRooms)
                print("Food prefered:",food)
                print("Activities:",activity)
                print("Room no:",room1)
                print("Room no:",room2)
                print("Room no:",room3)
            elif newAadhar=="All" or newAadhar=="all":
                with open("All.txt","r") as f:
                    for i in f:
                        name,age,phone,address,aadhaar,totalPerson,roomType,totalRooms,food,activity,room1,room2,room3,*extra=i.strip().split(",")
                        print("\nCustomer Details:")
                        print("Name:",name)
                        print("Age:",age)
                        print("Phone Number:",phone)
                        print("Address:",address)
                        print("Aadhaar:",aadhaar)
                        print("No. of person stay:",totalPerson)
                        print("\nRoom Details:")
                        print("Room Type:",roomType)
                        print("No.of Rooms:",totalRooms)
                        print("Food prefered:",food)
                        print("Activities:",activity)
                        print("Room no:",room1)
                        print("Room no:",room2)
                        print("Room no:",room3)
            elif newAadhar=="Exit" or newAadhar=="exit":
                exit()
            else:
                print("Invalid Aadhaar Number...")

#if option 4(Additional package) is choosed
    elif option==addPac:
        newAadhar=input("Enter your Aadhaar number:")
        with open("Customer Details.txt","r") as c:
            lines=c.readlines()
            adar=lines[5].split(":")[1].strip()
            if newAadhar==adar:
                need=input("\n✅Enter your further needs:")
                print("Your needs are noted and will be implemented.")
                print("\n\t\tThank You\t\t\n\t\tVisit Again\t\t")
                with open("needs.txt","w") as f:
                    f.write(need)
            else:
                need=input("\n✅Enter your needs:")
                print("\nYour needs are noted and will be implemented.")
                print("\n\t\tThank You\t\t\n\t\tVisit Again\t\t")
                with open("needs.txt","w") as f:
                    f.write(need)

            
        
         
                    
                

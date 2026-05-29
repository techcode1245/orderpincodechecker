navi_mumbai_pincodes = {
    400614,  # CBD Belapur
    400701,  # Ghansoli / Bamandongri
    400702,  # Uran
    400703,  # Vashi
    400705,  # Turbhe / Sanpada
    400706,  # Nerul / Juinagar / Seawoods
    400707,  # Dronagiri
    400708,  # Airoli
    400709,  # Koparkhairane
    410206,  # Panvel / New Panvel / Ulwe
    410208,  # Taloja
    410209,  # Kamothe / Khandeshwar / Khanda Colony
    410210,  # Kharghar
    410218,  # Kalamboli / Roadpali
    410221   # Ajivali
}

user_pincode = input("Enter your pincode for deliviery (max 6 chars): ")
max_length = 6

while True:
    if int(user_pincode) in navi_mumbai_pincodes:
        print("Thankyou.")
    else:
        print("Invalid pincode")
    if len(user_pincode) == max_length:  
        break

    print("Too many characters. Try again.")
    user_pincode = input("Enter your pincode for deliviery (max 6 chars): ")  # ✅ re-prompt moved inside loop

if int(user_pincode) in navi_mumbai_pincodes:
    print("Valid pincode, Your order can be shipped.")
else:
    print("Invalid pincode. Uh-Oh! Try another pincode.")
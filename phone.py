import phonenumbers
from phonenumbers import geocoder
phone_number1 = phonenumbers.parse("+918168860005")

print("\nphone numbers location\n")
print(geocoder.description_for_number(phone_number1,"en"));

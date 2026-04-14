# Input suhu dalam Celcius

c = float(input("Masukkan suhu dalam Celcius: "))

fahrenheit = (c * 9/5) + 32
reamur = c * 4/5
kelvin = c + 273.15

print("Suhu dalam Fahrenheit:", fahrenheit) 
print("Suhu dalam Reamur:", reamur)
print("Suhu dalam Kelvin:", kelvin)

# Input suhu dalam Fahrenheit
f = float(input("Masukkan suhu dalam Fahrenheit: "))

celcius = (f - 32) * 5/9
reamur = (f - 32) * 4/9
kelvin = (f - 32) * 5/9 + 273.15

print("Suhu dalam Celcius:", celcius)
print("Suhu dalam Reamur:", reamur)
print("Suhu dalam Kelvin:", kelvin)

# Input suhu dalam Reamur
r = float(input("Masukkan suhu dalam Reamur: "))

celcius = r * 5/4
kelvin = (r * 5/4) + 273.15
fahrenheit = (r * 9/4) + 32

print("Suhu dalam Celcius:", celcius)
print("Suhu dalam Kelvin:", kelvin)
print("Suhu dalam Fahrenheit:", fahrenheit)

# Input suhu dalam Kelvin
k = float(input("Masukkan suhu dalam Kelvin: "))

celcius = k - 273.15
reamur = (k - 273.15) * 4/5
fahrenheit = (k - 273.15) * 9/5 + 32

print("Suhu dalam Celcius:", celcius)
print("Suhu dalam Reamur:", reamur)
print("Suhu dalam Fahrenheit:", fahrenheit)


c = float(input("Masukkan suhu Celsius: "))

f = (c * 9/5) + 32
k = c + 273.15

print("%.1f °C = %.2f °F = %.2f K" % (c, f, k))
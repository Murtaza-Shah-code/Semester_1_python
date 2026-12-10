#space distances
import math
distance_km = int(input("give me the distance in km: "))

c = 299792.458 #speed of light

light_sec = distance_km/299792.458
AU = 149597870.7
in_AU = distance_km/AU
light_year = 9.461e12

print(f"In light sec: {light_sec:,.2f}")
print(f"In light year: {light_year:.3e}")
print(f"In Astrtonomical Unit: {in_AU:,.2f}")
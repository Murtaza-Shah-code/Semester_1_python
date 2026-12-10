var_sec = 3725
hour = var_sec // 3600
left_beh = var_sec % 3600 
min = left_beh // 60
sec_left = left_beh % 60
print(f"{hour} hours {min} mins and {sec_left} secs")
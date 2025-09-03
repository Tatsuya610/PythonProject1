speed_limit = int(input())
driving_speed = int(input())

# Calculate difference
diff = driving_speed - speed_limit

# Determine ticket amount
if diff <= -10:              # 10 mph under or slower
    print(50)
elif 6 <= diff <= 20:        # 6–20 mph over
    print(75)
elif 21 <= diff <= 40:       # 21–40 mph over
    print(150)
elif diff > 40:              # more than 40 mph over
    print(300)
else:
    print(0)                 # no ticket

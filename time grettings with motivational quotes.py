import time, random
quote=("Believe in yourself, you are capable of great things!",
    "Every day is a new opportunity to grow.",
    "Consistency beats motivation. Keep going!",
    "Small steps each day lead to big results.",
    "Your only limit is your mindset.")
timestamp=time.strftime('%H:%M:%S')
a=int(time.strftime('%H'))
if 4<=a<12:
    greet= "good morning master"
elif 12<=a<16:
    greet= "good afternoon master"
elif 16<=a<19:
    greet= "good evening mastaer"
elif 19<=a<24:
    greet= "good night master"
else:
    print("its midnight you should go to sleepp master",timestamp)
#random.choice chooses a random thing from quote above
b=random.choice(quote)
print(f"{greet} its {timestamp},{b}")    

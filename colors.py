color_list = ['red', 'orange', 'yellow', 'green', 'blue', 'purple']
complementary_pairs = [
        {'red', 'green'},
        {'blue', 'orange'},
        {'yellow', 'purple'}
]

color1 = input ("Enter the first color: ").lower()
color2 = input ("Enter the second color: ").lower()

if color1 not in color_list or color2 not in color_list:
    print("You did not enter one of red, orange, yellow, green, blue, or purple.")
else:
    user_pair = {color1, color2}
    if user_pair in complementary_pairs:
        print (f"{color1} and {color2} are complementary")
    else:
        print("These colors are not complementary.")
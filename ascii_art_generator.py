import pyfiglet


small_fonts = ["small", "mini", "banner"]

while True:
    word_choice = input("\nEnter the word you want to render in ASCII art: ")

    choice = input("Show (a)ll fonts or only (s)mall fonts? (a/s): ").lower()

    if choice == 's':
        font_list = small_fonts
    else:
        font_list = pyfiglet.FigletFont.getFonts()

    for font in font_list:
        try:
            print(f"Font: {font}")
            ascii_art = pyfiglet.figlet_format(word_choice, font=font)
            print(ascii_art)
            print("-" * 80)
        except Exception as e:
            # Some fonts might cause errors, skip them gracefully
            print(f"Skipping font {font}: {e}")


    option = input("Do you want to try another word? (y/n): ").lower()
    if option == 'n':
        print("Exiting the program. Goodbye!")
        break




# ascii_art = pyfiglet.figlet_format("<enter characters here", font=" <enter font here>")
# print(ascii_art)

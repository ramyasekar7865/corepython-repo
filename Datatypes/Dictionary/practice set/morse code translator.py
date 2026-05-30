#Define a dictionary of Morse code symbols
MORSE_CODE_DICT={
    'A': '.-',  'B': '-...', 'C': '-.-',  'D': '-..',  'E': '.',  'F': '..-.',  'G': '--.',
    'H': '....',  'I': '..', 'J': '.---',  'K': '-.-',  'L': '.-..',  'M': '--',  'N': '-.',
    'O': '---',  'P': '.--.', 'Q': '--.-',  'R': '.-.',  'S': '...',  'T': '-',  'U': '..-',
    'V': '...-',  'W': '.--', 'X': '-..-',  'Y': '-.--',  'Z': '--..',
    '0': '-----',  '1': '.----', '2': '..---',  '3': '...--',  '4': '....-',  '5': '.....',
    '6': '-....','7': '--...',  '8': '---..', '9': '----.',
    '':'/'
    }
def text_to_morse(text):
    text=text.upper()
    morse_code=' '.join(MORSE_CODE_DICT.get(char,char) for char in text)
    return morse_code
def morse_to_text(morse_code):#key value pair
    inv_morse_dict={v:k for k,v in MORSE_CODE_DICT.items()}
    morse_words=morse_code.split('/') #and morse_code.split('')
    text= ''.join(inv_morse_dict.get(code,'') for code in morse_words)
    return text
def main():
    while True:
        print("1.Text to Morse Code")
        print("2.Morse Code to Text")
        print("3.Exit")
        choice=input("Enter your choice:")       
        if choice=='1':
            input_text=input("Enter the text:")
            morse_code=text_to_morse(input_text)
            print("Text to Morse Code:", morse_code)
        elif choice=='2':
            input_morse=input("Enter the Morse code:")
            decoded_text=morse_to_text(input_morse)
            print("Morse Code to Text:",decoded_text)
        elif choice=='3':
            print("Existing the Morse Code Translator.")
            break
        else:          
            print("Invalid choice. Please select a valid option.")
if __name__=="__main__":
    main()
    
    
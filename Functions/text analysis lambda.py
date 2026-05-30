text=input("\nEnter a text:")
word_count=lambda text:len(text.split())
char_count=lambda text:len(text)
reverse_text=lambda text:text[::-1]
print("\nText Analysis:")
print("Word Count:",word_count(text))
print("Character Count:",char_count(text))
print("Reversed Text:",reverse_text(text))
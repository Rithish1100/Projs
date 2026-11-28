MORSE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
    "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
    "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
    "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
}

def text_to_morse(text):
    words = text.upper().split()
    morse_words =[]
    for word in words:
       letters = [MORSE[ch] for ch in word if ch in MORSE] 
       morse_words.append(" ".join(letters))
    return morse_words
    

sample = "SOS"
print(text_to_morse(sample))
# print(text_to_morse(input("Enter text: ")))
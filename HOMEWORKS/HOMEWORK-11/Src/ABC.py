# Creating a parent class
class Alphabet:
    """A universal class for working with alphabets"""
    def __init__(self, lang, letters):
        """Initializes the language and the list of letters"""
        self.lang = lang
        self.letters = list(letters)

    def print(self):
        """Displays all the letters of the alphabet on the screen"""
        print("".join(self.letters))

    def letters_num(self):
        """Returns the number of letters in the alphabet"""
        return len(self.letters)

# Creating a subclass
class EngAlphabet(Alphabet):
    """Class for working with the English alphabet"""

    # Non-public class attribute
    _letters_num = 26

    def __init__(self):
        """Initializes the English alphabet"""

        # Calling a parent class method
        super().__init__("En", "ABCDEFGHIJKLMNOPQRSTUVWXYZ")

    def s_en_letter(self, letter):
        """Checks if a letter belongs to the English alphabet"""

        # Checking length, ASCII, and whether it belongs to the alphabet
        return (
            len(letter) == 1
            and letter.isascii()
            and letter.upper() in self.letters
        )

    def letters_num(self):
        """Returns the number of letters from the class attribute"""

        # Overriding a parent class method
        return self._letters_num

    @staticmethod
    def example():
        """Returns a sample text in English"""
        return "I am a Batman."

# The main function of the program
def main():
    """Performs mandatory tests and manual letter checking"""

    # Creating a child class object
    alphabet = EngAlphabet()

    # Displaying the English alphabet
    print("English alphabet:")
    alphabet.print()

    # Displaying the number of letters
    print("Number of letters:", alphabet.letters_num())

    # Mandatory tests according to the task conditions
    print("F:", alphabet.s_en_letter("F"))
    print("Щ:", alphabet.s_en_letter("Щ"))

    # Displaying an example of English text
    print("Example:", alphabet.example())

    # Information about exiting the program
    print("===========================")
    print("To exit the program enter 0")
    print("===========================")

    # Interactive letter check
    while True:
        # Getting data from the user
        letter = input("\nEnter a letter (0 to exit): ")

        # Program termination condition
        if letter == "0":
            print("Program finished.")
            break

        # Validation of entered data
        if len(letter) != 1:
            print("Please enter only one character.")
            continue

        # Checking if a letter belongs to the alphabet
        if alphabet.s_en_letter(letter):
            print("The letter belongs to the English alphabet.")
        else:
            print("The letter does not belong to the English alphabet.")

# Program entry point
if __name__ == "__main__":
    main()

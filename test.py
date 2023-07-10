# An example for caesar encryption in qb

alphabet = "abcdefghijklmnopqrstuvwxyz"

def caesar(string, shift_factor):
    encrypted = ""

    for char in string:
        if char in alphabet:
            index = alphabet(char).index
            new_index = (index + shift_factor) % 26
            encrypted += alphabet[new_index]
        else:
            encrypted += char

    return encrypted
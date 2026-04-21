def caesar(text, shift, encrypt=True):

    if not isinstance(shift, int):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = - shift
    
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    encrypted_text = text.translate(translation_table)
    return encrypted_text

def encrypt(text, shift):
    return caesar(text, shift)
    
def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)

# # provide readable text to encrypt 
# encrypted_text = encrypt('\"The world is full of obvious things which nobody by any chance ever observes\" -Sherlock Holmes', 3)
# print(encrypted_text)

# #provide non-readable text to decrypt
# decrypted_text = decrypt(' \"Wkh zruog lv ixoo ri reylrxv wklqjv zklfk qrergb eb dqb fkdqfh hyhu revhuyhv\" -Vkhuorfn Krophv ', 3)
# print(decrypted_text)
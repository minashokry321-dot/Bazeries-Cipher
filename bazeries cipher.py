import string​
​
# converting the numbers to words using arrays​
def numbertowords(n):​
    ones = ["", "one", "two", "three", "four",​
            "five", "six", "seven", "eight", "nine"]​
​
    teens = ["ten", "eleven", "twelve", "thirteen",​
             "fourteen", "fifteen", "sixteen",​
             "seventeen", "eighteen", "nineteen"]​
​
    tens = ["", "", "twenty", "thirty", "forty",​
            "fifty", "sixty", "seventy", "eighty", "ninety"]​
​
    if n == 0:​
        return ""​
​
    if n < 10:​
        return ones[n]​
​
    if n < 20:​
        return teens[n - 10]​
​
    if n < 100:​
        return tens[n // 10] + ones[n % 10]​
​
    if n < 1000:​
        return ones[n // 100] + " hundred " + numbertowords(n % 100)​
​
    return "Number out of range"​
​
​
# creating the 2 maps using dictionaries​
def maps(key):​
    word = numbertowords(key)​
​
    #creating the key to words without spaces​
    unique = "".join(dict.fromkeys(word.upper().replace(" ", "")))​
​
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"   #the key map write in rows​
    keyed = unique + "".join(c for c in alphabet if c not in unique)   #removes the duplicated letters​
​
    plain = "AFLQVBGMRWCHNSXDIOTYEKPUZ"       #the map for normal alpha write in columns​
​
    encrypt_map = dict(zip(plain, keyed))​
    decrypt_map = {v: k for k, v in encrypt_map.items()}​
​
    return encrypt_map, decrypt_map​
​
​
#reverse each group of letters​
def reverse(text, key):​
    digits = [int(d) if d != "0" else 10 for d in str(key)]​
​
    result = ""​
    pos = 0​
    i = 0​
​
    while pos < len(text):​
        size = digits[i % len(digits)]​
        group = text[pos:pos + size]​
​
        result += group[::-1]​
​
        pos += size​
        i += 1​
​
    return result​
​
​
#the main encryption and decryption algo​
def bazeries(text, key, decrypt=False): #if decrypt is false so the method will encrypt if it is true will decrypt​
    if not 1 <= key <= 999:​
        raise ValueError("the key must be between 1 and 999")​
​
    encrypt_map, decrypt_map = maps(key)​
​
    positions = [                                  #to save the order of letters and chars​
        (i, c.islower())​
        for i, c in enumerate(text)​
        if c.upper() in string.ascii_uppercase​
    ]​
​
    letters = "".join(​
        c.upper().replace("J", "I")​
        for c in text​
        if c.upper() in string.ascii_uppercase​
    )​
​
    if decrypt:​
        letters = "".join(decrypt_map[c] for c in letters)​
        letters = reverse(letters, key)​
    else:​
        letters = reverse(letters, key)​
        letters = "".join(encrypt_map[c] for c in letters)​
​
    result = list(text)​
#loop for returning the word order​
    for (pos, lower), c in zip(positions, letters):​
        result[pos] = c.lower() if lower else c​
​
    return "".join(result)​
​
​
def main():​
    print("=== bazeries cipher ===")​
​
    while True:​
        print("1. encrypt")​
        print("2. decrypt")​
        print("3. exit")​
​
        choice = input("choose: ")​
​
        if choice == "3":​
            print("goodbye!")​
            break​
​
        if choice not in ["1", "2"]:​
            print("invalid")​
            continue​
​
        try:                 #to keep the code running​
            key = int(input("enter the key: "))​
            text = input("enter the text: ")

            if choice == "1":​
                result = bazeries(text, key)​
                print("encrypted text:", result)​
                print("")​
            else:​
                result = bazeries(text, key, True)​
                print("decrypted text:", result)​
                print("")​
​
        except ValueError as e:​
            print("error:", e)​
​
main()​

​
print("This python program calculates the total number of letters in the written form of numbers up to 1000 (inclusive), using British number writing format, that is, using 'and' where necessary. :))")

def number_to_letters(number):
    ones = { 1 : 'one', 2 : 'two', 3 : 'three', 4 : 'four', 5 : 'five',
             6 : 'six', 7 : 'seven', 8 : 'eight', 9 : 'nine', 10: 'ten',
             11: 'eleven', 12: 'twelve', 13: 'thirteen', 14: 'fourteen', 15: 'fifteen',
             16 : 'sixteen', 17 : 'seventeen', 18 : 'eighteen' , 19: 'nineteen'
        }
    
    tens = { 2: 'twenty', 3: 'thirty', 4: 'fourty', 5: 'fifty', 6: 'sixty', 7: 'seventy', 8 : 'eighty', 9: 'ninety'}

    if number < 20:
        return ones[number]
    elif number < 100:
        Ten, One = divmod(number, 10)
        return tens[Ten] + ( "-" + ones[One] if One else "")
    elif number < 1000:
        hundred, remainder = divmod(number, 100)
        word = ones[hundred] + " " + 'hundred'
        if remainder: 
            word +=  " and " + number_to_letters(remainder)
        return word
    elif number == 1000:
        return 'one thousand'
    else:
        raise ValueError('Number must between 1 to 1000')

total_number_of_letters = sum(len(number_to_letters(number).replace('-', "").replace(" ", "")) for number in range (1,1001))

print(total_number_of_letters)

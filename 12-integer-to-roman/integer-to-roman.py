class Solution:
    def intToRoman(self, num: int) -> str:
        integer_roman_dict = roman_integer_dict = {
            "I": 1, "IV": 4, "V": 5, "IX": 9, "X": 10, "XL": 40, "L": 50, "XC": 90, "C": 100, "CD": 400, "D": 500, "CM": 900, "M": 1000 }

        output = ""
        while num :
            for i in list(integer_roman_dict.keys())[::-1]:
                count  = num//integer_roman_dict[i]
                if count > 0:
                    output = output + "".join([i]*count)
                    num = num % integer_roman_dict[i]
        return output


        
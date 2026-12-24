class Solution(object):
    def letterCombinations(self, digits):

        if not digits:
            return []

        digit_to_letters = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        all_combinations = []
        current_combination = []

        def backtrack(digit_position):

            if digit_position == len(digits):
                all_combinations.append("".join(current_combination))
                return

            current_digit = digits[digit_position]
            possible_letters = digit_to_letters[current_digit]

            for letter in possible_letters:

                current_combination.append(letter)

                backtrack(digit_position + 1)

                current_combination.pop()

        backtrack(0)

        return all_combinations

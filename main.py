from user_input_validator import UserInputValidator

validator_1 = UserInputValidator()
validator_2 = UserInputValidator()

value_list_1 = ["3", "-7", "xyz", "10", "115", "3.5"]
value_list_2 = ["-20", "24", "hello", "42", "0", "1999"]

res_1 = validator_1.validate_positive_integers(value_list_1)
res_2 = validator_2.validate_positive_integers(value_list_2)

print("Validator 1 results:", res_1)
print("Validator 2 results:", res_2)
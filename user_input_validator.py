class UserInputValidator:
    def validate_positive_integers(self, values):
        valid_values = []
        for value in values:
            try:
                num = int(value)
                if num >0:
                    valid_values.append(num)
            except ValueError:
                continue

        self.display_message()
        return valid_values
    
    def display_message(self):
        print ("Positive integer validation completed.")


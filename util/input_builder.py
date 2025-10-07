class InputBuilder:
    def __init__(self):
        self.prompt = "Enter value: "
        self.type = str
        self.options = None
        self.convert_case = None 

    def set_prompt(self, prompt: str):
        self.prompt = prompt
        return self

    def set_type(self, input_type):
        self.type = input_type
        return self

    def set_options(self, options: list):
        self.options = options
        return self

    def set_case(self, case: str):
        self.convert_case = case
        return self

    def build(self):
        while True:
            user_input = input(self.prompt)
            
            if self.convert_case == "upper":
                user_input = user_input.upper()
            elif self.convert_case == "lower":
                user_input = user_input.lower()

            try:
                if self.type == int:
                    user_input = int(user_input)
                elif self.type == float:
                    user_input = float(user_input)
            except ValueError:
                print("Please enter a valid value.\n")
                continue

            if self.options and user_input not in self.options:
                print(f"Please enter one of the valid options: {self.options}\n".replace("'", ""))
                continue

            return user_input

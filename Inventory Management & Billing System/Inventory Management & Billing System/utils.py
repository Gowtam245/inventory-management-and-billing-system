def get_valid_input(prompt, cast_type):
    while True:
        try:
            return cast_type(input(prompt))
        except ValueError:
            print(f"Please enter a valid {cast_type.__name__}.")

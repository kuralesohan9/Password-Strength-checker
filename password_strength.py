import re


class PasswordChecker:
    def __init__(self):
        print("Welcome to password strength checker!")

    def check_strength(self, password):
        """
        Check password strength based on defined conditions
        """
        issues = []

        if len(password) < 8:
            issues.append("weak: password length is less than 8")

        if not any(char.isdigit() for char in password):
            issues.append("weak: password must include a number")

        if not any(char.isupper() for char in password):
            issues.append("weak: password must include an uppercase character")

        if not any(char.islower() for char in password):
            issues.append("weak: password must include a lowercase character")

        if not re.search(r"[!@#$%^&*()<>,.:{}|]", password):
            issues.append("medium: password must include a special character")

        if issues:
            return issues
        else:
            return ["Your password is secure!"]

    def run(self):
        """
        Run the interactive password checker
        """
        while True:
            password = input("Enter the password (or type 'exit' to quit): ")

            if password.lower() == "exit":
                print("Thank you for using the tool")
                break

            results = self.check_strength(password)
            for result in results:
                print(result)


# Run the password checker
if __name__ == "__main__":
    checker = PasswordChecker()
    checker.run()

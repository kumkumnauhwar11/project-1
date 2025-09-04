import random

import string



print(" remember your password must contain: \n special characters \n numbers \n alphabets")

class password_generator:

    def __init__(self, length = 8,use_digits = True,
                  use_upper_case = True, use_symbols = True):
        self.length = length
        self.use_digits = use_digits
        self.use_upper_case  = use_upper_case
        self.use_symbols = use_symbols

    def generator_password(self):
        characters = string.ascii_lowercase


        if self.use_digits:
            characters += string.digits

        if self.use_upper_case:
            characters += string.ascii_uppercase

        if self.use_symbols:
            characters += string.punctuation  

        password = []            

        if self.use_upper_case:
            password.append(random.choice(string.ascii_uppercase))
        if self.use_digits:
            password.append(random.choice(string.digits))
        if self.use_symbols:
            password.append(random.choice(string.punctuation))
        password.append(random.choice(string.ascii_lowercase)) 

        while len(password)   < self.length:
            password.append(random.choice(characters))

        random.shuffle(password)    
        return "".join(password)
    

    def check_strengthz(self,password):
        length = len(password)
        score = 0
        has_lower = False
        has_upper = False
        has_digits = False
        has_symbols = False

        for i in password:
            if i.islower():
                has_lower = True

            elif i.isupper():
             has_upper = True

            elif i.isdigit():
                has_digits = True
            
            elif i in string.punctuation: 
                has_symbols = True


        if has_lower: score += 1
        if has_upper: score += 1
        if has_digits: score += 1
        if has_symbols: score += 1
        if len(password) >= 12: score += 1   




        if score <= 2:
            return "Weak ❌"
        elif score == 3:
            return "Moderate ⚠️"
        elif score == 4:
            return "Strong ✅"
        else:
            return "Very Strong 🔒" 
            

pass_gen = password_generator(length = 8)    
print("\n The generated password: ", 
      pass_gen.generator_password())        

print(" Password Strength : ", pass_gen.check_strengthz(pass_gen.generator_password()))
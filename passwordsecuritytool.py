def check_password_strength(password):
    strength=0
    feedback=[]
    
    if len(password)>=8:
        strength+=1
    else:
        feedback.append("Password should be at least 8 characters long")
    
    has_upper=False
    for char in password:
        if char.isupper():
            has_upper=True
            break
    if has_upper:
        strength+=1
    else:
        feedback.append("Add uppercase letters")
    
    has_lower=False
    for char in password:
        if char.islower():
            has_lower=True
            break
    if has_lower:
        strength+=1
    else:
        feedback.append("Add lowercase letters")
    
    has_digit=False
    for char in password:
        if char.isdigit():
            has_digit=True
            break
    if has_digit:
        strength+=1
    else:
        feedback.append("Add numbers")
    
    special_chars="!@#$%^&*()_+-=[]{}|;:,.<>?"
    has_special=False
    for char in password:
        if char in special_chars:
            has_special=True
            break
    if has_special:
        strength+=1
    else:
        feedback.append("Add special characters (!@#$%)")
    
    if strength==5:
        return "Strong",feedback
    elif strength>=3:
        return "Medium",feedback
    else:
        return "Weak",feedback

def login_system():
    users={
        "admin":"Admin@123",
        "user1":"Pass@word1"
    }
    
    print("\n Secure Login System ")
    attempts=3
    
    while attempts>0:
        username=input("\nEnter username: ")
        password=input("Enter password: ")
        
        if username in users:
            if users[username]==password:
                print("\nLogin successful! Welcome,",username)
                return True
            else:
                attempts-=1
                if attempts>0:
                    print(f"Wrong password. {attempts} attempts remaining")
                else:
                    print("Account locked. Too many failed attempts")
                    return False
        else:
            attempts-=1
            if attempts>0:
                print(f"User not found. {attempts} attempts remaining")
            else:
                print("Too many failed attempts")
                return False
    
    return False

def main():
    print("="*40)
    print("   PASSWORD SECURITY TOOL")
    print("="*40)
    
    while True:
        print("\nMenu:")
        print("1. Check Password Strength")
        print("2. Secure Login System")
        print("3. Exit")
        
        choice=input("\nEnter your choice (1-3): ")
        
        if choice=="1":
            password=input("\nEnter a password to check: ")
            strength,feedback=check_password_strength(password)
            
            print(f"\nPassword Strength: {strength}")
            if feedback:
                print("\nSuggestions:")
                for suggestion in feedback:
                    print("-",suggestion)
            else:
                print("Your password is strong!")
        
        elif choice=="2":
            login_system()
        
        elif choice=="3":
            print("\nThank you for using Password Security Tool!")
            break
        
        else:
            print("\nInvalid choice. Please enter 1, 2, or 3")

main()
from zxcvbn import zxcvbn
import bcrypt

def check_password_strength(password: str)-> str:
    """
    Evaluate a password's strength using the zxcvbn library and return a
    human-readable message describing the result.

    Parameters
    ----------
    password : str
        The password to evaluate.

    Returns
    -------
    str
        A short message describing the strength. For weak passwords the
        message includes feedback (warning and suggestions).

    Examples (doctests)
    -------------------
    >>> check_password_strength('Tr0ub4dor&3')
    Very Strong Password
    >>> check_password_strength('password')
    Weak password, score: 0
    Warning: This is a top-10 common password.
    Suggestion: Add another word or two. Uncommon words are better.
    """
    result = zxcvbn(password)
    password_score = result['score']

    if password_score == 4:
        response = "Very Strong Password"
    elif password_score == 3:
        response = "Password strength is OK"
    else:
        password_feedback = result.get("feedback",{}) #if feedback field doesn't exist return a empty dictnaory {}
        password_warning = password_feedback.get("warning")
        password_suggestion = password_feedback.get("suggestions")

        response = f"Weak password, score: {password_score}"
        response += f"\nWarning: {password_warning}"
        response += "\nSuggestion:"

        for suggestion in password_suggestion:
            response += f" {suggestion}"
        
    return response


def hash_password(password: str)-> bytes:
    """
    Hash a password by adding a random salt using bcrypt

        Parameters
    ----------
    password : str
        The password to hashed.

    Returns
    -------
    bytes
        hashed password in bytes.

    Examples (doctests)
    -------------------
    >>> hash_password("Good@password@34")
    b'$2b$12$JN68r1Tur2ZdmMnsyR7uo.lT7bKUJQW4zKcDmHH8RZ3cU1iPMjaWy' #this will change for each time when function runs
    """
    random_salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(), random_salt)

    return hashed

def verify_password(entered_password: str, hashed_password: bytes)-> str:
    """
    Check if the password entered is same as hashed password stored

    Parameters
    ----------
    entered_password : str
        The password to check.
    
    hashed_password : bytes
        The hashed password in the database.

    Returns
    -------
    str
        A short conferming message is the password is correct or not.

    Examples (doctests)
    -------------------
    >>> verify_password("Good@password@34","b'$2b$12$JN68r1Tur2ZdmMnsyR7uo.lT7bKUJQW4zKcDmHH8RZ3cU1iPMjaWy")
    Password is correct. Access granted!!!

    >>> verify_password("Good@password@678","b'$2b$12$JN68r1Tur2ZdmMnsyR7uo.lT7bKUJQW4zKcDmHH8RZ3cU1iPMjaWy")
    Incorrect password. Access denied
    """
    if bcrypt.checkpw(entered_password.encode(), hashed_password):
        return "Password is correct. Access granted!!!"
    else:
        return "Incorrect password. Access denied"



if __name__ =="__main__":
    password = str(input("Enter a strong password: "))
    hashed_password = hash_password(password)
    print(hashed_password)
    password2 = str(input("Re-entered your password to verify:"))

    print(verify_password(password2,hashed_password))



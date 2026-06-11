# ===================================
# SIMPLE AI-POWERED CALCULATOR
# ===================================
# This is a beginner-friendly calculator
# It performs basic math and explains what it does!

# Step 1: Create a function to do the math
def perform_calculation(num1, num2, operation):
    """
    This function takes two numbers and an operation,
    then does the math and returns the result.
    
    Args:
        num1: First number (the starting number)
        num2: Second number (the number we're using)
        operation: What to do (+, -, *, /)
    
    Returns:
        The answer to the calculation
    """
    
    # Check which operation the user chose
    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        # Special case: can't divide by zero!
        if num2 == 0:
            return "Error: Can't divide by zero!"
        result = num1 / num2
    else:
        return "Error: Invalid operation!"
    
    return result


# Step 2: Create an AI function that explains the calculation
def ai_explanation(num1, num2, operation, result):
    """
    This function uses "AI" to explain what the calculator did.
    It's like having a robot describe the math in human words!
    
    Args:
        num1: First number
        num2: Second number
        operation: The math operation
        result: The answer we got
    
    Returns:
        A sentence explaining the calculation
    """
    
    # Dictionary of words for each operation
    operation_words = {
        '+': 'added',
        '-': 'subtracted',
        '*': 'multiplied',
        '/': 'divided'
    }
    
    # Get the word for this operation
    word = operation_words.get(operation, 'calculated')
    
    # Create the explanation sentence
    explanation = f"I {word} {num1} and {num2} to get {result}"
    
    return explanation


# Step 3: Main calculator program
def main():
    """
    This is the main program that runs the calculator.
    It asks the user for input and shows results.
    """
    
    print("\n" + "="*40)
    print("🧮 WELCOME TO THE AI CALCULATOR! 🤖")
    print("="*40 + "\n")
    
    # Keep running until the user says to stop
    while True:
        try:
            # Ask for the first number
            num1_input = input("Enter first number: ")
            num1 = float(num1_input)  # Convert text to a number
            
            # Ask for the second number
            num2_input = input("Enter second number: ")
            num2 = float(num2_input)  # Convert text to a number
            
            # Ask which operation they want
            operation = input("Choose operation (+, -, *, /): ")
            
            # Do the calculation
            result = perform_calculation(num1, num2, operation)
            
            # Show the result
            print(f"\n📊 Result: {num1} {operation} {num2} = {result}")
            
            # Get the AI explanation
            if isinstance(result, (int, float)):  # Only explain if it's a valid number
                explanation = ai_explanation(num1, num2, operation, result)
                print(f"🤖 AI says: \"{explanation}\"")
            else:
                print(f"🤖 AI says: \"{result}\"")
            
            print()  # Add a blank line for readability
            
            # Ask if they want to do another calculation
            again = input("Want another calculation? (yes/no): ").lower()
            
            # If they don't say yes, stop the program
            if again != 'yes' and again != 'y':
                print("\n👋 Thanks for using the AI Calculator! Goodbye!\n")
                break
        
        except ValueError:
            # This happens if the user enters text instead of a number
            print("❌ Error: Please enter valid numbers!\n")


# Step 4: Run the program
if __name__ == "__main__":
    main()

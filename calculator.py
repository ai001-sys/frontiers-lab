"""
Simple calculator module with some common bugs
"""

def divide(a, b):
    """Divides two numbers"""
    # BUG: No check for division by zero
    return a / b


def get_average(numbers):
    """Calculate average of a list of numbers"""
    # BUG: No check for empty list
    return sum(numbers) / len(numbers)


def read_config(filename):
    """Read configuration from a file"""
    # BUG: File is not closed properly (resource leak)
    file = open(filename, 'r')
    data = file.read()
    return data


def process_items(items):
    """Process a list of items"""
    results = []
    # BUG: Off-by-one error - will miss the last item
    for i in range(len(items) - 1):
        results.append(items[i] * 2)
    return results


def get_user_data(user_dict, user_id):
    """Get user data from dictionary"""
    # BUG: No check if user_id exists in dictionary
    return user_dict[user_id]


class DataProcessor:
    def __init__(self):
        self.data = None

    def process(self):
        """Process data"""
        # BUG: No check if data is None before processing
        return self.data.upper()

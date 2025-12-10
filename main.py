
import configparser
from socket import fromfd
# import statistics from statistics_op
from stats_op import Statistics
import statistics

def read_numbers_from_ini(filename='configuration/data.ini'):
    """Read comma-separated numbers from INI file"""
    config = configparser.ConfigParser()
    config.read(filename)

    # Get the comma-separated values
    values_string = config.get('Numbers', 'values')
    # print(values_string)

    # Split and convert to float 
    numbers = [float(x.strip()) for x in values_string.split(',')]

    return numbers

def display_menu():
    """Display the selection menu"""
    print("\n" + "="*50)
    print("Select calculations to display:")
    print("1. Mean")
    print("2. Median")
    print("3. Mode")
    print("4. Standard Deviation")
    print("5. Variance")
    print("6. All")
    print("7. Quit")
    print("=" *50)

def display_statistics(stats_obj, choices):
    """Display selected statistics"""
    print("\n" + "-"*50)
    print("RESULTS:")
    print("-"*50)

    if '6' in choices or 'all' in [c.lower() for c in choices]:
        choices = ['1', '2', '3', '4', '5']
        
    if '1' in choices:
        print(f"Mean:{stats_obj.get_mean():.4f}")
    if '2' in choices:
        print(f"Median:{stats_obj.get_median():.4f}")
    if '3' in choices:
        print(f"Mode:{stats_obj.get_mode()}")
    if '4' in choices:
        print(f"Standard Deviation:{stats_obj.get_std_dev():.4f}")
    if '5' in choices:
        print(f"Variance:{stats_obj.get_variance():.4f}")

    print("-"*50)

def main():
    """Main program function"""
    print("Statistical Analysis Program")
    print("="*50)

    # Read numbers from INI file
    try:
        numbers = read_numbers_from_ini('configuration/data.ini')
        print(f"Numbers from file: {','.join(map(str,numbers))}")
        print(f"Total count: {len(numbers)}")
        print(f"Total count: {len(numbers)}")
    except Exception as e:
        print(f"Error reading file: {e}")
        return
        
    """Create Statistics object"""
    stats_obj = Statistics(numbers)

    while True:
        display_menu()

        choice = input("\nEnter your choices(comma-separated, e.g. 1,2,3,4,5 or 6 for all): ")

        if '7' in choice or choice.lower() == 'quit':
            print("Thank you for using Statistical Analysis Program!")
            break

        choices = [c.strip() for c in choice.split(',')]
        display_statistics(stats_obj, choices)

if __name__== "__main__":
    main()

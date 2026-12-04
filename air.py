
# AIRSCOPE UK - UK Air Quality Monitoring & Analytics


# Function to display the welcome screen
def welcome():
    print("""
====================================
       WELCOME TO AIRSCOPE UK
   UK Air Quality Monitoring System
====================================

Your air quality data, made simple!
""")


# Function to display all city data
def display_city_data(air_quality_data):
    print("\n========== AIR QUALITY DATA ==========")
    print("CITY".ljust(15), "AQI".rjust(15))
    print("-" * 31)

    for city, aqi in air_quality_data.items():
        if aqi is None:
            print(city.ljust(15), "Not entered".rjust(15))
        else:
            print(city.ljust(15), str(aqi).rjust(15))

    print("=" * 31)


# Function to add or update city data
def add_city_data(air_quality_data):
    city = input("\nEnter city name: ").strip().title()

    if city not in air_quality_data:
        print("Error: Please enter a valid UK capital city!")
        return

    try:
        aqi = float(input("Enter AQI value: "))

        if not 0 <= aqi < float("inf"):
            print("Error: Please enter a valid non-negative AQI!")
            return

    except ValueError:
        print("Error: Please enter a valid number!")
        return

    air_quality_data.update({city: aqi})

    print(f"\n{city} has been updated successfully!")


# Function to find the highest AQI
def find_highest_aqi(air_quality_data):
    highest_aqi = max(air_quality_data.values())

    for city, aqi in air_quality_data.items():
        if aqi == highest_aqi:
            print(f"\nHighest AQI: {city} = {aqi}")


# Function to find the lowest AQI
def find_lowest_aqi(air_quality_data):
    lowest_aqi = min(air_quality_data.values())

    for city, aqi in air_quality_data.items():
        if aqi == lowest_aqi:
            print(f"\nLowest AQI: {city} = {aqi}")


# Function to sort cities by AQI
def sort_city_data(air_quality_data):

    print("\n========== SORTING OPTIONS ==========")
    print("1. Lowest to highest")
    print("2. Highest to lowest")

    order = input("\nSelect sorting order: ").strip()

    if order == "1":
        sorted_cities = sorted(
            air_quality_data, key=air_quality_data.get
        )

    elif order == "2":
        sorted_cities = sorted(
            air_quality_data, key=air_quality_data.get, reverse=True
        )

    else:
        print("\nInvalid sorting option!")
        return

    print("\n====== CITIES SORTED BY AQI ======")
    print("CITY".ljust(15), "AQI".rjust(15))
    print("-" * 31)

    for city in sorted_cities:
        aqi = air_quality_data.get(city)
        print(city.ljust(15), str(aqi).rjust(15))

    print("=" * 31)


# Function to search for a city
def search_city(air_quality_data):
    city = input("\nEnter city to search: ").strip().title()

    if city in air_quality_data:
        aqi = air_quality_data.get(city)

        if aqi is None:
            print(f"\nNo AQI has been entered for {city}.")
        else:
            print(f"\n{city} has an AQI of {aqi}")

    else:
        print("\nCity not found!")


# Function to calculate the average AQI
def calculate_average_aqi(air_quality_data):
    total_aqi = sum(air_quality_data.values())
    number_of_cities = len(air_quality_data)

    if total_aqi == float("inf"):
        print("\nError: AQI values are too large to calculate.")
        return

    average_aqi = total_aqi / number_of_cities

    print(f"\nAverage AQI: {average_aqi:.2f}")


# Function to compare two cities
def compare_cities(air_quality_data):

    print("\n========== CITY COMPARISON ==========")

    first_city = input("Enter first city: ").strip().title()
    second_city = input("Enter second city: ").strip().title()

    if first_city not in air_quality_data:
        print("\nError: First city not found!")
        return

    if second_city not in air_quality_data:
        print("\nError: Second city not found!")
        return

    if first_city == second_city:
        print("\nError: Please select two different cities!")
        return

    first_aqi = air_quality_data.get(first_city)
    second_aqi = air_quality_data.get(second_city)

    if first_aqi is None or second_aqi is None:
        print("\nPlease enter AQI readings for both cities first.")
        return

    difference = abs(first_aqi - second_aqi)

    print("\nCITY".ljust(15), "AQI".rjust(15))
    print("-" * 31)

    print(first_city.ljust(15), str(first_aqi).rjust(15))
    print(second_city.ljust(15), str(second_aqi).rjust(15))

    print("-" * 31)
    print(f"AQI difference: {difference:.2f}")

    if first_aqi > second_aqi:
        print(f"{first_city} has the higher AQI.")

    elif second_aqi > first_aqi:
        print(f"{second_city} has the higher AQI.")

    else:
        print("Both cities have the same AQI.")

    print("=" * 31)


# Function to analyse cities against the average AQI
def analyse_average_aqi(air_quality_data):

    total_aqi = sum(air_quality_data.values())
    number_of_cities = len(air_quality_data)

    if total_aqi == float("inf"):
        print("\nError: AQI values are too large to calculate.")
        return

    average_aqi = total_aqi / number_of_cities

    print("\n========== AQI ANALYSIS ==========")
    print(f"\nOverall average AQI: {average_aqi:.2f}\n")

    print("CITY".ljust(15), "AQI".rjust(8),
          "STATUS".rjust(18))
    print("-" * 43)

    for city, aqi in air_quality_data.items():

        if aqi > average_aqi:
            status = "Above average"

        elif aqi < average_aqi:
            status = "Below average"

        else:
            status = "Equal to average"

        print(city.ljust(15), str(aqi).rjust(8),
              status.rjust(18))

    print("=" * 43)


# Function to display the main menu
def display_menu():
    print("\n========== AIRSCOPE UK ==========")
    print("1. Add or update city data")
    print("2. Display all city data")
    print("3. Find highest AQI")
    print("4. Find lowest AQI")
    print("5. Sort cities by AQI")
    print("6. Search for a city")
    print("7. Calculate average AQI")
    print("8. Exit")
    print("9. Compare two cities")
    print("10. Analyse AQI against average")


# Storing UK capital cities
air_quality_data = {
    "London": None,
    "Cardiff": None,
    "Edinburgh": None,
    "Belfast": None
}


# Calling the welcome and display functions
welcome()
display_city_data(air_quality_data)

print("\nSelect an option below to get started.")


# Main menu
while True:

    display_menu()

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        add_city_data(air_quality_data)

    elif choice == "2":
        display_city_data(air_quality_data)

    elif choice == "6":
        search_city(air_quality_data)

    elif choice == "8":
        print("\nThank you for using AIRSCOPE UK!")
        break

    elif choice == "9":
        compare_cities(air_quality_data)

    elif choice in ["3", "4", "5", "7", "10"]:

        if None in air_quality_data.values():
            print("\nPlease enter AQI values for all four cities first.")
            continue

        if choice == "3":
            find_highest_aqi(air_quality_data)

        elif choice == "4":
            find_lowest_aqi(air_quality_data)

        elif choice == "5":
            sort_city_data(air_quality_data)

        elif choice == "7":
            calculate_average_aqi(air_quality_data)

        elif choice == "10":
            analyse_average_aqi(air_quality_data)

    else:
        print("\nInvalid choice! Please enter a number from 1 to 10.")

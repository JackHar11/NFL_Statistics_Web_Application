from scraper.scraper import Scraper


def main():
    """
    This method is the entry point of the program. It contains a menu that allows user to make a selection.
    :return: Void
    """

    # Create a menu using case statements
    while True:
        print("A) Scrape website to check for new data\nB) Look at currently saved data")
        selection = input("Please select an option above: ")
        if selection == 'a' or selection == 'A':
            # initiate parsing of tables
            scraper_object = Scraper()
            scraper_object.initiate_parsing()
        elif selection == 'b' or selection == "B":
            ...
        else:
            print("Invalid input. Try again.")


if __name__ == "__main__":
    main()






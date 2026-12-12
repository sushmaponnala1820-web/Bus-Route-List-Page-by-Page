
from pages import load_routes, display_page, get_total_pages


def main():

    routes = load_routes()

    if not routes:
        print("No bus routes found!")
        return

    current_page = 1
    total_pages = get_total_pages(routes)

    while True:

        display_page(routes, current_page)

        print("\n========== MENU ==========")
        print("1. Next Page")
        print("2. Previous Page")
        print("3. Jump to Page")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            if current_page < total_pages:
                current_page += 1
            else:
                print("You are already on the last page!")

        elif choice == "2":

            if current_page > 1:
                current_page -= 1
            else:
                print("You are already on the first page!")

        elif choice == "3":

            try:
                page = int(input("Enter page number: "))

                if 1 <= page <= total_pages:
                    current_page = page
                else:
                    print("Invalid page! Choose between 1 and", total_pages)

            except ValueError:
                print("Please enter a valid number!")

        elif choice == "4":

            print("Thank you for using Bus Route Management!")
            break

        else:
            print("Invalid choice! Please select 1 to 4.")


if __name__ == "__main__":
    main()

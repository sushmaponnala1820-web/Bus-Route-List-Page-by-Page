

import math

ROUTES_PER_PAGE = 10


def load_routes():
    routes = []

    with open("bus.txt", "r") as file:
        for line in file:
            data = line.strip().split(",")

            if len(data) == 8:
                routes.append(data)

    return routes


def get_total_pages(routes):
    return math.ceil(len(routes) / ROUTES_PER_PAGE)


def display_page(routes, page_number):
    total_pages = get_total_pages(routes)

    if page_number < 1 or page_number > total_pages:
        print("Invalid page number!")
        return

    start = (page_number - 1) * ROUTES_PER_PAGE
    end = start + ROUTES_PER_PAGE

    page_routes = routes[start:end]

    print("\n========== BUS ROUTE LIST ==========")
    print("Route | From | To | Time | Type | Seats | KM | Fare")
    print("-" * 85)

    for route in page_routes:
        print(" | ".join(route))

    print("-" * 85)
    print(f"Page {page_number} of {total_pages}")
    print(f"Showing {len(page_routes)} routes")

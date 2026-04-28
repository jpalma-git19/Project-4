import time
print()
def me(name, delay=0.1):
    """*+-> Jefferson Palma <-+*"""
    for letter in name:
        print(letter, end="", flush=True)
        time.sleep(delay)
    print() 

me("*+-> Jefferson Palma <-+*")

import heapq

#runway queue
runway_queue = []

#counts the requests
request_counter = 0

#Creates a new plane request
def new_plane_request():
    global request_counter

    print("\n---> New Plane Request <---")

    #priority validation
    while True:
        try:
            priority = int(input("Enter priority (1 = Emergency, 2 = Urgent, 3-10 = Normal): "))
            if 1 <= priority <= 10:
                break
            print("Priority must be between 1 and 10.")
        except ValueError:
            print("Invalid input. Enter a number.")

    flight_number = input("Enter flight number: ").strip().upper()

    #flight type
    while True:
        flight_type = input("Flight type (arrival/departure): ").strip().lower()
        if flight_type in ("arrival", "departure"):
            break
        print("Invalid input. Type 'arrival' or 'departure'.")

    origin = input("Enter origin: ").strip().title()
    destination = input("Enter destination: ").strip().title()

    #this ncrease requests order
    request_counter += 1

    plane = {
        "flight_number": flight_number,
        "flight_type": flight_type,
        "origin": origin,
        "destination": destination
    }

    #Push into heap
    heapq.heappush(runway_queue, (priority, request_counter, plane))

    print_plane_message(priority, plane, request_counter, "new")

#view next plane the peek heap

def view_next_plane():
    if not runway_queue:
        print("\nNo planes in queue.")
        return

    priority, order, plane = runway_queue[0]

    print("\n-+- Next Plane Scheduled <-+-")
    display_plane(priority, order, plane)

#Dispatch next plane, pop

def dispatch_next_plane():
    if not runway_queue:
        print("\nNo planes to dispatch.")
        return

    priority, order, plane = heapq.heappop(runway_queue)

    print_plane_message(priority, plane, order, "dispatch")

# Show all planes (sorted view)

def show_all_planes():
    if not runway_queue:
        print("\nNo planes waiting.")
        return

    print("\n--- All Waiting Planes ---")

    for idx, (priority, order, plane) in enumerate(sorted(runway_queue), 1):
        print(f"\n[{idx}]")
        display_plane(priority, order, plane)


#display plae info

def display_plane(priority, order, plane):
    print(f"Flight: {plane['flight_number']} | Type: {plane['flight_type']}")
    print(f"From: {plane['origin']} → To: {plane['destination']}")
    print(f"Priority: {priority} | Request #: {order}")

#plane message

def print_plane_message(priority, plane, order, mode):
    flight = plane["flight_number"]
    ftype = plane["flight_type"]
    origin = plane["origin"]
    destination = plane["destination"]

    action = "LAND" if ftype == "arrival" else "DEPART"
    place = origin if ftype == "arrival" else destination

    #new request
    if mode == "new":
        if priority == 1:
            print(f"\nEmergency: Flight {flight} must {action} immediately at {place} "
                  f"(From {origin} → {destination})")
        elif priority == 2:
            print(f"\nUrgent: Flight {flight} scheduled to {action.lower()} {place} soon "
                  f"(From {origin} → {destination})")
        else:
            print(f"\nFlight {flight} added to queue | Priority {priority} "
                  f"| {origin} → {destination}")

    #dispach
    elif mode == "dispatch":
        past = "landed" if ftype == "arrival" else "departed"

        if priority == 1:
            print(f"\nCRISIS AVERTED: Flight {flight} has safely {past} {place}")
        elif priority == 2:
            print(f"\nUrgent flight {flight} has successfully {past} {place}")
        else:
            print(f"\nFlight {flight} has completed {past} normally")

#Main Menu

def main():
    while True:
        print("\n==+> AIRPORT RUNWAY SYSTEM <+==")
        print("1. New plane request")
        print("2. View next plane")
        print("3. Dispatch next plane")
        print("4. Show all planes")
        print("5. Exit")

        choice = input("Choose option: ").strip()

        if choice == "1":
            new_plane_request()
        elif choice == "2":
            view_next_plane()
        elif choice == "3":
            dispatch_next_plane()
        elif choice == "4":
            show_all_planes()
        elif choice == "5":
            print("\nShutting down runway system. Safe flights")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
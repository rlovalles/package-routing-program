# **Package Routing Program**
A Python-based delivery routing program built for a Salt Lake City delivery company. The program optimizes package deliveries using a self-adjusting nearest-neighbor algorithm and a hash table.

## **Problem:** 
The delivery company needed a solution to route three delivery trucks across 40 packages, three trucks, two drivers, and maintaining a total mileage under 140-miles. Each package had specific constraints: delivery deadlines, truck assignments, delayed arrivals, and one package with an address that was not available until 10:20 am.

## **Solution:**
The program uses a nearest-neighbor algorithm to dynamically build each truck's route based on its current location. The truck selects the closest undelivered package and repeats until all packages are delivered. A custom hash table stores all package data and supports O(1) average lookup and update times.

## **Features:**
- Hash table with chaining for collision handling
- Nearest-neighbor algorithm that adjusts dynamically based on truck location
- Ability to check a package's status at any point in the day
- Interactive command-line interface for live status lookup and mileage tracking

## **Results:**
- All 40 packages delivered on time
- Combined mileage across all three trucks: 102.6 miles
- Tightest deadline met: Package 15 delivered at 8:12 am against a 9:00 am deadline

## **Technologies:**
- Python 3.14
- PyCharm Community Edition
- CSV module
- No external libraries

## **How to Run:**
1. Clone the repository
2. Open the project in PyCharm
3. Make sure package_file.csv and distance_table.csv are in the same folder as main.py
4. Run main.py
5. Use the interactive menu to look up package statuses or view total mileage

## Screenshots

**Status at 9:00 AM** (delayed package still waiting at the hub)
![Status at 9:00](screenshots/0900-delayed.png)

**Status at 10:00 AM** (status of packages at 1000)
![Status at 10:00](screenshots/1000-status.png)

**Total mileage across all three trucks**
![Total mileage](screenshots/total-mileage.png)

**Exiting the program**
![Exiting the program](screenshots/exiting-program.png)


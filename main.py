from analyzer import *

def main():
    path = "purchases.txt"
    out = "report.txt"

    purchases = read_purchases(path)
    errors = count_errors(path)

    write_report(purchases, errors, out)
    print("Report written to", out)


if __name__ == "_main_":
    main()
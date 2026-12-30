
def calculate_fine(book_type, days):
    if book_type == "standard":
        if days <= 5:
            fine = days * 5
        else:
            fine = (5 * 5) + ((days - 5) * 10)

    elif book_type == "reference":
        fine = days * 20

    else:
        return -1

    return fine


def apply_discount(fine, member_type):
    if member_type == "premium":
        fine = fine - (fine * 20 / 100)

    return fine


book_type = input("Enter book type: ").lower()
days = int(input("Enter overdue days: "))
member_type = input("Enter membership type: ").lower()

total_fine = calculate_fine(book_type, days)

if total_fine == -1:
    print("Invalid book type")
else:
    final_fine = apply_discount(total_fine, member_type)
    print("Total Fine: Rs.", final_fine)

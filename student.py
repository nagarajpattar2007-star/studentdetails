# student.py
def get_student_details(name, usn, college, city):
    return {"name": name, "usn": usn, "college": college, "city": city, "email": email}


if __name__ == "__main__":
    n = input("Name: ")
    u = input("USN: ")
    c = input("College: ")
    ct = input("City: ")
    em = input("Email: ")
    print(get_student_details(n, u, c, ct,em))
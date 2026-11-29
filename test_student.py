
from student import get_student_details

def test_student_details():
    res = get_student_details("Nagu", "01FE25BCA226", "KLETECH", "Hubballi", nagu@email.com)
    assert res["name"] == "Nagu"
    assert res["usn"] == "01FE25BCA226"
    assert res["college"] == "KLETECH"
    assert res["city"] == "Hubballi"
    assert res["email"]== "nagu@gmail.com"
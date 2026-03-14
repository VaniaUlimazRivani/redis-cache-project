from app.domain.student import Student

# Simulated database dictionary
_DB = {
    "101": Student(nim="101", name="Andi", major="Informatics"),
    "102": Student(nim="102", name="Budi", major="Information Systems"),
    "103": Student(nim="103", name="Citra", major="Information Technology"),
    "104": Student(nim="104", name="Dewi", major="Computer Engineering"),
}


def get_student(nim: str):
    """Retrieve student from simulated database."""
    return _DB.get(str(nim))

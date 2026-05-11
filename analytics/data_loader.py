import csv


class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")

        try:
            with open(self.filename, encoding="utf-8") as file:
                reader = csv.DictReader(file)
                self.students = list(reader)

            print("Data loaded successfully:", len(self.students), "students")
            return self.students

        except FileNotFoundError:
            print("Error: File", self.filename, "not found. Please check the filename.")
            return []

        except Exception as e:
            print("Error:", e)
            return []

    def preview(self, n=5):
        print("First", n, "rows:")
        print("-" * 30)

        for student in self.students[:n]:
            print(
                student["student_id"],
                "|",
                student["age"],
                "|",
                student["gender"],
                "|",
                student["country"],
                "| GPA:",
                student["GPA"]
            )

        print("-" * 30)

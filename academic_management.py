from pathlib import Path


class AcademicManagementSystem:
    def __init__(self, directory_path):
        """
        Constructor:
        - Accepts directory_path
        - Stores it as an instance attribute
        - Creates directory if it does not exist
        """
        self.directory_path = Path(directory_path)
        self.directory_path.mkdir(parents=True, exist_ok=True)

    def store_student_info(self, reg_no, name, level):
        """
        Stores student information only if
        the student does NOT already exist
        """
        file_path = self.directory_path / "students.txt"

        # Create file if it does not exist
        if not file_path.exists():
            file_path.touch()

        # Read existing content to check duplication
        with file_path.open("r", encoding="utf-8") as file:
            content = file.read()

            if f"RegNo: {reg_no}" in content:
                print(f"Umunyeshuri ufite RegNo {reg_no} asanzwe ahari.")
                return

        # Append new student if not found
        with file_path.open("a", encoding="utf-8") as file:
            file.write(f"RegNo: {reg_no}\n")
            file.write(f"Amazina: {name}\n")
            file.write(f"Icyiciro: {level}\n")
            file.write("------------------\n")

        print(f"Umunyeshuri {name} yongewemo neza.")

    def read_student_info(self):
        """
        Reads and displays all student information
        """
        file_path = self.directory_path / "students.txt"

        if not file_path.exists():
            print("Nta banyeshuri babitswe.")
            return

        with file_path.open("r", encoding="utf-8") as file:
            print(file.read())
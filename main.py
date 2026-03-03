from academic_management import AcademicManagementSystem

# Create system
ams = AcademicManagementSystem("academic_records")

# Add students (Kinyarwanda names)
ams.store_student_info("GEN/001", "Habimana Jean Pierre", "L3")
ams.store_student_info("GEN/002", "Mukamana Chantal", "L5")
ams.store_student_info("GEN/003", "Niyonzima Emmanuel", "L3")

# Try inserting a duplicate
ams.store_student_info("GEN/001", "Habimana Jean Pierre", "L4")

# Read stored students
ams.read_student_info()
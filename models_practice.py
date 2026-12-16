class StudyNote:
    def __init__(self, title, subject, content, pages, status):
        self.title = title
        self.subject = subject
        self.content = content
        self.pages = pages
        self.status = status

    # Method 1: Return the total number of pages
    def total_pages(self):
        return self.pages

    # Method 2: Check if the note can be saved
    def can_save(self):
        if self.pages <= 0:
            return False
        return True

    # Display the object in a readable format
    def __str__(self):
        return f"{self.title} - {self.subject} ({self.pages} pages)"

    # Convert the object into a dictionary
    def to_dict(self):
        return {
            "title": self.title,
            "subject": self.subject,
            "content": self.content,
            "pages": self.pages,
            "status": self.status
        }


# Create three StudyNote objects
notes = [
    StudyNote("Python Basics", "Programming", "Introduction to Python", 15, "Completed"),
    StudyNote("Database Design", "Database", "Learning SQL and ERD", 20, "In Progress"),
    StudyNote("Network Security", "Networking", "Understanding network protection", 12, "Not Started")
]


# Display each object using a loop and f-strings
print("STUDYNEST STUDY NOTES")
print("=" * 50)

for note in notes:
    print(f"Study Note: {note}")
    print(f"Dictionary: {note.to_dict()}")
    print(f"Total Pages: {note.total_pages()}")
    print(f"Can Save: {note.can_save()}")
    print("-" * 50)


# Test the business rule
print("\nBUSINESS RULE TESTING")
print("=" * 50)

valid_note = StudyNote("Web Development", "WST2", "Learning Django", 10, "In Progress")
invalid_note = StudyNote("Empty Note", "Programming", "No content", 0, "Not Started")

print(f"Valid Note: {valid_note}")
print(f"Can Save: {valid_note.can_save()}")

print("-" * 50)

print(f"Invalid Note: {invalid_note}")
print(f"Can Save: {invalid_note.can_save()}")

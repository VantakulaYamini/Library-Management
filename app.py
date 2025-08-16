
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import os
from datetime import datetime

DB_FILE = "library.db"

class LibraryManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("1000x600")

        # Create main frame
        self.main_frame = ttk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # ✅ Create status_var first to avoid AttributeError
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        self.status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor="w")
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        # Initialize database
        self.create_database()

        # Create tabs
        self.create_add_tab()
        self.create_update_tab()
        self.create_delete_tab()
        self.create_issue_tab()
        self.create_return_tab()
        self.create_view_tab()

    def create_database(self):
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                year INTEGER,
                isbn TEXT
            )
        """)
        c.execute("""
            CREATE TABLE IF NOT EXISTS issued (
                issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_id INTEGER,
                issued_to TEXT,
                issue_date TEXT,
                FOREIGN KEY(book_id) REFERENCES books(id)
            )
        """)
        conn.commit()
        conn.close()

    def create_add_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Add Book")

        ttk.Label(tab, text="Title:").grid(row=0, column=0, padx=10, pady=10)
        self.title_entry = ttk.Entry(tab)
        self.title_entry.grid(row=0, column=1, padx=10, pady=10)

        ttk.Label(tab, text="Author:").grid(row=1, column=0, padx=10, pady=10)
        self.author_entry = ttk.Entry(tab)
        self.author_entry.grid(row=1, column=1, padx=10, pady=10)

        ttk.Label(tab, text="Year:").grid(row=2, column=0, padx=10, pady=10)
        self.year_entry = ttk.Entry(tab)
        self.year_entry.grid(row=2, column=1, padx=10, pady=10)

        ttk.Label(tab, text="ISBN:").grid(row=3, column=0, padx=10, pady=10)
        self.isbn_entry = ttk.Entry(tab)
        self.isbn_entry.grid(row=3, column=1, padx=10, pady=10)

        add_button = ttk.Button(tab, text="Add Book", command=self.add_book)
        add_button.grid(row=4, column=0, columnspan=2, pady=10)

    def create_update_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Update Book")

        ttk.Label(tab, text="Book ID:").grid(row=0, column=0, padx=10, pady=10)
        self.update_id_entry = ttk.Entry(tab)
        self.update_id_entry.grid(row=0, column=1, padx=10, pady=10)

        ttk.Label(tab, text="New Title:").grid(row=1, column=0, padx=10, pady=10)
        self.update_title_entry = ttk.Entry(tab)
        self.update_title_entry.grid(row=1, column=1, padx=10, pady=10)

        ttk.Label(tab, text="New Author:").grid(row=2, column=0, padx=10, pady=10)
        self.update_author_entry = ttk.Entry(tab)
        self.update_author_entry.grid(row=2, column=1, padx=10, pady=10)

        ttk.Label(tab, text="New Year:").grid(row=3, column=0, padx=10, pady=10)
        self.update_year_entry = ttk.Entry(tab)
        self.update_year_entry.grid(row=3, column=1, padx=10, pady=10)

        ttk.Label(tab, text="New ISBN:").grid(row=4, column=0, padx=10, pady=10)
        self.update_isbn_entry = ttk.Entry(tab)
        self.update_isbn_entry.grid(row=4, column=1, padx=10, pady=10)

        update_button = ttk.Button(tab, text="Update Book", command=self.update_book)
        update_button.grid(row=5, column=0, columnspan=2, pady=10)

    def create_delete_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Delete Book")

        ttk.Label(tab, text="Book ID:").grid(row=0, column=0, padx=10, pady=10)
        self.delete_id_entry = ttk.Entry(tab)
        self.delete_id_entry.grid(row=0, column=1, padx=10, pady=10)

        delete_button = ttk.Button(tab, text="Delete Book", command=self.delete_book)
        delete_button.grid(row=1, column=0, columnspan=2, pady=10)

    def create_issue_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Issue Book")

        ttk.Label(tab, text="Book ID:").grid(row=0, column=0, padx=10, pady=10)
        self.issue_book_id_entry = ttk.Entry(tab)
        self.issue_book_id_entry.grid(row=0, column=1, padx=10, pady=10)

        ttk.Label(tab, text="Issued To:").grid(row=1, column=0, padx=10, pady=10)
        self.issued_to_entry = ttk.Entry(tab)
        self.issued_to_entry.grid(row=1, column=1, padx=10, pady=10)

        issue_button = ttk.Button(tab, text="Issue Book", command=self.issue_book)
        issue_button.grid(row=2, column=0, columnspan=2, pady=10)

        self.issue_tree = ttk.Treeview(tab, columns=("ID", "Book ID", "Issued To", "Date"), show="headings")
        for col in self.issue_tree["columns"]:
            self.issue_tree.heading(col, text=col)
        self.issue_tree.grid(row=3, column=0, columnspan=2, pady=10)

        self.view_issued_books()

    def create_return_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Return Book")

        ttk.Label(tab, text="Issue ID:").grid(row=0, column=0, padx=10, pady=10)
        self.return_issue_id_entry = ttk.Entry(tab)
        self.return_issue_id_entry.grid(row=0, column=1, padx=10, pady=10)

        return_button = ttk.Button(tab, text="Return Book", command=self.return_book)
        return_button.grid(row=1, column=0, columnspan=2, pady=10)

    def create_view_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="View Books")

        self.book_tree = ttk.Treeview(tab, columns=("ID", "Title", "Author", "Year", "ISBN"), show="headings")
        for col in self.book_tree["columns"]:
            self.book_tree.heading(col, text=col)
        self.book_tree.pack(fill=tk.BOTH, expand=True)

        view_button = ttk.Button(tab, text="Refresh List", command=self.view_books)
        view_button.pack(pady=10)

    # CRUD Methods
    def add_book(self):
        title = self.title_entry.get()
        author = self.author_entry.get()
        year = self.year_entry.get()
        isbn = self.isbn_entry.get()
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("INSERT INTO books (title, author, year, isbn) VALUES (?, ?, ?, ?)",
                  (title, author, year, isbn))
        conn.commit()
        conn.close()
        self.status_var.set("Book added successfully")
        self.view_books()

    def update_book(self):
        book_id = self.update_id_entry.get()
        title = self.update_title_entry.get()
        author = self.update_author_entry.get()
        year = self.update_year_entry.get()
        isbn = self.update_isbn_entry.get()
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("""UPDATE books SET title=?, author=?, year=?, isbn=? WHERE id=?""",
                  (title, author, year, isbn, book_id))
        conn.commit()
        conn.close()
        self.status_var.set("Book updated successfully")
        self.view_books()

    def delete_book(self):
        book_id = self.delete_id_entry.get()
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("DELETE FROM books WHERE id=?", (book_id,))
        conn.commit()
        conn.close()
        self.status_var.set("Book deleted successfully")
        self.view_books()

    def issue_book(self):
        book_id = self.issue_book_id_entry.get()
        issued_to = self.issued_to_entry.get()
        issue_date = datetime.now().strftime("%Y-%m-%d")
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("INSERT INTO issued (book_id, issued_to, issue_date) VALUES (?, ?, ?)",
                  (book_id, issued_to, issue_date))
        conn.commit()
        conn.close()
        self.status_var.set("Book issued successfully")
        self.view_issued_books()

    def return_book(self):
        issue_id = self.return_issue_id_entry.get()
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("DELETE FROM issued WHERE issue_id=?", (issue_id,))
        conn.commit()
        conn.close()
        self.status_var.set("Book returned successfully")
        self.view_issued_books()

    def view_books(self):
        for row in self.book_tree.get_children():
            self.book_tree.delete(row)
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("SELECT * FROM books")
        rows = c.fetchall()
        for row in rows:
            self.book_tree.insert("", tk.END, values=row)
        conn.close()
        self.status_var.set(f"Displaying {len(rows)} books")

    def view_issued_books(self):
        for row in self.issue_tree.get_children():
            self.issue_tree.delete(row)
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("SELECT * FROM issued")
        rows = c.fetchall()
        for row in rows:
            self.issue_tree.insert("", tk.END, values=row)
        conn.close()
        self.status_var.set(f"Displaying {len(rows)} issued books")

if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryManagementSystem(root)
    root.mainloop()

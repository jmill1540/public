# sql1.py
"""Volume 1: SQL 1 (Introduction).
<John>
<MATH 321 Sec 001>
<11/19>
"""

import csv
import numpy as np
import sqlite3 as sql
from matplotlib import pyplot as plt

# Problems 1, 2, and 4
def student_db(db_file="students.db", student_info="student_info.csv",
                                      student_grades="student_grades.csv"):
    """Connect to the database db_file (or create it if it doesn’t exist).
    Drop the tables MajorInfo, CourseInfo, StudentInfo, and StudentGrades from
    the database (if they exist). Recreate the following (empty) tables in the
    database with the specified columns.

        - MajorInfo: MajorID (integers) and MajorName (strings).
        - CourseInfo: CourseID (integers) and CourseName (strings).
        - StudentInfo: StudentID (integers), StudentName (strings), and
            MajorID (integers).
        - StudentGrades: StudentID (integers), CourseID (integers), and
            Grade (strings).

    Next, populate the new tables with the following data and the data in
    the specified 'student_info' 'student_grades' files.

                MajorInfo                         CourseInfo
            MajorID | MajorName               CourseID | CourseName
            -------------------               ---------------------
                1   | Math                        1    | Calculus
                2   | Science                     2    | English
                3   | Writing                     3    | Pottery
                4   | Art                         4    | History

    Finally, in the StudentInfo table, replace values of −1 in the MajorID
    column with NULL values.

    Parameters:
        db_file (str): The name of the database file.
        student_info (str): The name of a csv file containing data for the
            StudentInfo table.
        student_grades (str): The name of a csv file containing data for the
            StudentGrades table.
    """
    with sql.connect(db_file) as conn:
        cur = conn.cursor()

        # Drop tables if they already exist
        cur.execute("DROP TABLE IF EXISTS MajorInfo;")
        cur.execute("DROP TABLE IF EXISTS CourseInfo;")
        cur.execute("DROP TABLE IF EXISTS StudentInfo;")
        cur.execute("DROP TABLE IF EXISTS StudentGrades;")

        # Create empty tables
        cur.execute("""
            CREATE TABLE MajorInfo (
                MajorID   INTEGER,
                MajorName TEXT
            );
        """)
        cur.execute("""
            CREATE TABLE CourseInfo (
                CourseID   INTEGER,
                CourseName TEXT
            );
        """)
        cur.execute("""
            CREATE TABLE StudentInfo (
                StudentID   INTEGER,
                StudentName TEXT,
                MajorID     INTEGER
            );
        """)
        cur.execute("""
            CREATE TABLE StudentGrades (
                StudentID INTEGER,
                CourseID  INTEGER,
                Grade     TEXT
            );
        """)

        majors = [
            (1, "Math"),
            (2, "Science"),
            (3, "Writing"),
            (4, "Art"),
        ]
        cur.executemany(
            "INSERT INTO MajorInfo VALUES (?, ?);",
            majors
        )

        # Insert CourseInfo rows
        courses = [
            (1, "Calculus"),
            (2, "English"),
            (3, "Pottery"),
            (4, "History"),
        ]
        cur.executemany(
            "INSERT INTO CourseInfo VALUES (?, ?);",
            courses
        )

        # Insert StudentInfo rows from CSV
        rows = []
        with open(student_info, newline="") as infile:
            reader = csv.reader(infile)
            for row in reader:
                if not row:
                    continue
                try:
                    sid = int(row[0])
                    name = row[1]
                    mid = int(row[2])
                except (ValueError, IndexError):
                    # Skip header or malformed rows
                    continue
                rows.append((sid, name, mid))
        cur.executemany(
            "INSERT INTO StudentInfo VALUES (?, ?, ?);",
            rows
        )

        # Insert StudentGrades rows from CSV
        grade_rows = []
        with open(student_grades, newline="") as infile:
            reader = csv.reader(infile)
            for row in reader:
                if not row:
                    continue
                try:
                    sid = int(row[0])
                    cid = int(row[1])
                    grade = row[2]
                except (ValueError, IndexError):
                    # Skip header or malformed rows
                    continue
                grade_rows.append((sid, cid, grade))
        cur.executemany(
            "INSERT INTO StudentGrades VALUES (?, ?, ?);",
            grade_rows
        )

        cur.execute(
            "UPDATE StudentInfo "
            "SET MajorID = NULL "
            "WHERE MajorID == -1;"
        )


# Problems 3 and 4
def earthquakes_db(db_file="earthquakes.db", data_file="us_earthquakes.csv"):
    """Connect to the database db_file (or create it if it doesn’t exist).
    Drop the USEarthquakes table if it already exists, then create a new
    USEarthquakes table with schema
    (Year, Month, Day, Hour, Minute, Second, Latitude, Longitude, Magnitude).
    Populate the table with the data from 'data_file'.

    For the Minute, Hour, Second, and Day columns in the USEarthquakes table,
    change all zero values to NULL. These are values where the data originally
    was not provided.

    Parameters:
        db_file (str): The name of the database file.
        data_file (str): The name of a csv file containing data for the
            USEarthquakes table.
    """
    with sql.connect(db_file) as conn:
        cur = conn.cursor()

        # Drop table if it already exists.
        cur.execute("DROP TABLE IF EXISTS USEarthquakes;")

        # Create the USEarthquakes table.
        cur.execute("""
            CREATE TABLE USEarthquakes (
                Year      INTEGER,
                Month     INTEGER,
                Day       INTEGER,
                Hour      INTEGER,
                Minute    INTEGER,
                Second    INTEGER,
                Latitude  REAL,
                Longitude REAL,
                Magnitude REAL
            );
        """)

        # Read the CSV and insert rows.
        rows = []
        with open(data_file, newline="") as infile:
            reader = csv.reader(infile)
            for row in reader:
                # Skip empty lines.
                if not row:
                    continue
                try:
                    year   = int(row[0])
                    month  = int(row[1])
                    day    = int(row[2])
                    hour   = int(row[3])
                    minute = int(row[4])
                    second = int(row[5])
                    lat    = float(row[6])
                    lon    = float(row[7])
                    mag    = float(row[8])
                except (ValueError, IndexError):
                    # This will skip the header row or any malformed row.
                    continue

                rows.append((year, month, day, hour, minute, second, lat, lon, mag))

        cur.executemany(
            "INSERT INTO USEarthquakes VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);",
            rows
        )

        # Problem 4
        # Remove rows with zero magnitude.
        cur.execute(
            "DELETE FROM USEarthquakes "
            "WHERE Magnitude == 0;"
        )

        # Replace 0s in Day/Hour/Minute/Second with NULL.
        cur.execute(
            "UPDATE USEarthquakes "
            "SET Day = NULL "
            "WHERE Day == 0;"
        )
        cur.execute(
            "UPDATE USEarthquakes "
            "SET Hour = NULL "
            "WHERE Hour == 0;"
        )
        cur.execute(
            "UPDATE USEarthquakes "
            "SET Minute = NULL "
            "WHERE Minute == 0;"
        )
        cur.execute(
            "UPDATE USEarthquakes "
            "SET Second = NULL "
            "WHERE Second == 0;"
        )

# Problem 5
def prob5(db_file="students.db"):
    """Query the database for all tuples of the form (StudentName, CourseName)
    where that student has an 'A' or 'A+'' grade in that course. Return the
    list of tuples.

    Parameters:
        db_file (str): the name of the database to connect to.

    Returns:
        (list): the complete result set for the query.
    """
    with sql.connect(db_file) as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT SI.StudentName, CI.CourseName
            FROM StudentInfo AS SI, StudentGrades AS SG, CourseInfo AS CI
            WHERE SI.StudentID == SG.StudentID
              AND SG.CourseID == CI.CourseID
              AND (SG.Grade == 'A' OR SG.Grade == 'A+');
        """)
        result = cur.fetchall()
    return result


# Problem 6
def prob6(db_file="earthquakes.db"):
    """Create a single figure with two subplots: a histogram of the magnitudes
    of the earthquakes from 1800-1900, and a histogram of the magnitudes of the
    earthquakes from 1900-2000. Also calculate and return the average magnitude
    of all of the earthquakes in the database.

    Parameters:
        db_file (str): the name of the database to connect to.

    Returns:
        (float): The average magnitude of all earthquakes in the database.
    """
    # Query the database for magnitudes
    with sql.connect(db_file) as conn:
        cur = conn.cursor()

        # 19th century: 1800–1899
        cur.execute("""
            SELECT Magnitude
            FROM USEarthquakes
            WHERE Year BETWEEN 1800 AND 1899;
        """)
        mags_19 = np.ravel(cur.fetchall())

        # 20th century: 1900–1999
        cur.execute("""
            SELECT Magnitude
            FROM USEarthquakes
            WHERE Year BETWEEN 1900 AND 1999;
        """)
        mags_20 = np.ravel(cur.fetchall())

        # Average magnitude of ALL earthquakes
        cur.execute("""
            SELECT AVG(Magnitude)
            FROM USEarthquakes;
        """)
        avg_mag = cur.fetchone()[0]

    # Create the histograms
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    # 19th century histogram
    axes[0].hist(mags_19, bins=20)
    axes[0].set_title("19th Century (1800–1899)")
    axes[0].set_xlabel("Magnitude")
    axes[0].set_ylabel("Count")

    # 20th century histogram
    axes[1].hist(mags_20, bins=20)
    axes[1].set_title("20th Century (1900–1999)")
    axes[1].set_xlabel("Magnitude")
    axes[1].set_ylabel("Count")

    plt.tight_layout()
    plt.savefig("earthquakes.png")

    return float(avg_mag)

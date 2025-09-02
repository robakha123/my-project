CREATE TABLE Users (
    id BIGINT PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    role TEXT CHECK (role IN ('student', 'instructor', 'admin'))
);


CREATE TABLE Courses (
    id BIGINT PRIMARY KEY,
    title TEXT NOT NULL,
    instructor_id BIGINT NOT NULL,
    FOREIGN KEY (instructor_id) REFERENCES Users(id)
);

CREATE TABLE Enrollments (
    id BIGINT PRIMARY KEY,
    user_id BIGINT NOT NULL,
    course_id BIGINT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES Users(id),
    FOREIGN KEY (course_id) REFERENCES Courses(id)
);

CREATE TABLE Assignments (
    id BIGINT PRIMARY KEY,
    title TEXT NOT NULL,
    course_id BIGINT NOT NULL,
    instructor_id BIGINT NOT NULL,
    FOREIGN KEY (course_id) REFERENCES Courses(id),
    FOREIGN KEY (instructor_id) REFERENCES Users(id)
);

CREATE TABLE Submissions (
    id BIGINT PRIMARY KEY,
    assignment_id BIGINT NOT NULL,
    user_id BIGINT NOT NULL,
    grade BIGINT CHECK (grade BETWEEN 0 AND 100),
    FOREIGN KEY (assignment_id) REFERENCES Assignments(id),
    FOREIGN KEY (user_id) REFERENCES Users(id)
);
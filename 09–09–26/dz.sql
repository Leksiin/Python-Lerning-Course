CREATE TABLE groups (
    group_id INT PRIMARY KEY,
    group_name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE students (
    student_id INT PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    group_id INT NOT NULL,
    FOREIGN KEY (group_id) REFERENCES groups(group_id)
);

CREATE TABLE teachers (
    teacher_id INT PRIMARY KEY,
    teacher_name VARCHAR(100) NOT NULL
);

CREATE TABLE subjects (
    subject_id INT PRIMARY KEY,
    subject_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE grades (
    student_id INT NOT NULL,
    subject_id INT NOT NULL,
    exam_date DATE NOT NULL,
    teacher_id INT NOT NULL,
    grade INT NOT NULL,
    PRIMARY KEY (student_id, subject_id, exam_date),
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (subject_id) REFERENCES subjects(subject_id),
    FOREIGN KEY (teacher_id) REFERENCES teachers(teacher_id)
);

INSERT INTO groups VALUES (1, 'Группа А'), (2, 'Группа Б');

INSERT INTO students VALUES
(1, 'Петров П.', 1),
(2, 'Иванов И.', 1),
(3, 'Сидоров С.', 2),
(4, 'Петров П.', 1),
(5, 'Кузнецов К.', 2);

INSERT INTO teachers VALUES
(5, 'Петрова М.'), (7, 'Смирнов А.'), (8, 'Козлова Е.');

INSERT INTO subjects VALUES
(1, 'Математика'), (2, 'Физика'), (3, 'Информатика');

INSERT INTO grades VALUES
(1, 1, '2026-01-15', 5, 4),
(2, 2, '2026-01-20', 7, 3),
(3, 1, '2026-01-18', 5, 5),
(4, 3, '2026-01-25', 8, 5),
(5, 2, '2026-01-22', 7, 4);

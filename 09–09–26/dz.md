# Домашняя работа 3-4. Нормализация базы данных

## Часть 1. Теоретический анализ

### Первичный ключ

Первичный ключ исходной таблицы:

**(student_id, subject_id, exam_date)**

- `student_id` отдельно не подходит — один студент может иметь несколько результатов.
- `subject_id` отдельно не подходит — один предмет сдают разные студенты.
- `exam_date` отдельно не подходит — в одну дату бывает несколько результатов.

### Функциональные зависимости

```
student_id -> student_name, group_id
group_id -> group_name
teacher_id -> teacher_name
subject_id -> subject_name
(student_id, subject_id, exam_date) -> grade
```

### Транзитивные зависимости

- `student_id -> group_id -> group_name`
- `teacher_id -> teacher_name`
- `subject_id -> subject_name`

### Нормальная форма

Исходная таблица в **1НФ** — все значения атомарные.

До **2НФ** не доведена: есть зависимости неключевых полей от части составного ключа, например `student_id -> student_name`.

Значит, таблица не находится и в **3НФ** (есть транзитивные зависимости).

## Часть 2. Нормализация до 3НФ

### Итоговый список таблиц

1. `groups` — группы
2. `students` — студенты
3. `teachers` — преподаватели
4. `subjects` — предметы
5. `grades` — результаты тестов

### Типизация колонок вместо `???`

| Колонка | Тип | Параметры |
|---|---|---|
| student_id | INT | PRIMARY KEY |
| student_name | VARCHAR(100) | NOT NULL |
| group_id | INT | FOREIGN KEY, NOT NULL |
| group_name | VARCHAR(50) | NOT NULL, UNIQUE |
| teacher_id | INT | PRIMARY KEY |
| teacher_name | VARCHAR(100) | NOT NULL |
| subject_id | INT | PRIMARY KEY |
| subject_name | VARCHAR(100) | NOT NULL, UNIQUE |
| exam_date | DATE | NOT NULL (часть ключа) |
| grade | INT | NOT NULL |

### Схема данных

```
groups
   |
   | 1:N
   v
students ---- 1:N ---- grades ---- N:1 ---- subjects
                         |
                         N:1
                         |
                      teachers
```

### SQL-запросы

SQL-запросы в `dz.sql`.

OPTIONS (SKIP=1)
LOAD DATA
INFILE 'C:\uis\students.csv'
APPEND INTO TABLE students
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
TRAILING NULLCOLS
(student_id, full_name, grade_level,
 date_of_birth DATE "YYYY-MM-DD",
 guardian_phone, national_id, annual_fee)
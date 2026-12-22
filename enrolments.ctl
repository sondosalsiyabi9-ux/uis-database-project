OPTIONS (SKIP=1)
LOAD DATA
INFILE 'C:\uis\enrolments.csv'
APPEND INTO TABLE enrolments
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
TRAILING NULLCOLS
(enrolment_id, student_id, subject, term, mark)
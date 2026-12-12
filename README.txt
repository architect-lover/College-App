First of all, you need to create a Database, which you can create by using following query:

CREATE DATABASE CHHAPRO;

Here I used CHHAPRO, but you can use any name for the database you want. Now, we need to create a Database Table, which you can create by following QUERY:

CREATE TABLE Students_Info (Student_Key int PRIMARY KEY, Name VARCHAR(55), Semester int, Course VARCHAR(55));

Here I used students_Info, but you can use any name for the database you want. Now, you can just put data inside the table by using the following query:
INSERT INTO students_Info (Student_key, Name, Semester, Course) Values (1, "YOUR NAME", 3, "course_name");


Now, we need to create a Database Table to store location of your photo, which you can create by following QUERY:

CREATE TABLE Students_images (image_id int PRIMARY KEY,Student_Key INT, FOREIGN KEY (Student_Key) REFERENCES Students_Info(Student_Key)
, image_path VARCHAR(255));

Now, you can just put image location's data inside the table by using the following query:
INSERT INTO students_images (image_id , Student_key , image_path ) Values (1 , 1, "image_path");



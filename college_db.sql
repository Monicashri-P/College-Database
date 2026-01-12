CREATE DATABASE college_data;
USE college_data;
show tables;
Select * from students;
CREATE TABLE students(student_id INT AUTO_INCREMENT PRIMARY KEY,
      name VARCHAR(50),
      department VARCHAR(30),
      email VARCHAR(50));
      
CREATE TABLE faculty(faculty_id INT AUTO_INCREMENT PRIMARY KEY,
      name VARCHAR(50),
      department VARCHAR(30),
      subject VARCHAR(30));
Select * from faculty;
CREATE TABLE courses(course_id INT AUTO_INCREMENT PRIMARY KEY,
      course_name VARCHAR(50),
      department VARCHAR(30),
      credits INT(10));
Select * from courses;
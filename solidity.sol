pragma solidity ^0.8.20;

contract StudentData {

    // Structure to store student details
    struct Student {
        uint rollNo;
        string name;
        uint age;
        string course;
    }

    // Array to store student records
    Student[] public students;

    // Add student details
    function addStudent(
        uint _rollNo,
        string memory _name,
        uint _age,
        string memory _course
    ) public {
        students.push(Student(_rollNo, _name, _age, _course));
    }

    // Get student details using index
    function getStudent(uint _index)
        public
        view
        returns (uint, string memory, uint, string memory)
    {
        require(_index < students.length, "Invalid student index");

        Student memory s = students[_index];

        return (s.rollNo, s.name, s.age, s.course);
    }

    // Get total number of students
    function getStudentCount() public view returns (uint) {
        return students.length;
    }

    // Fallback function
    fallback() external payable {
    }

    // Receive function
    receive() external payable {
    }
}

const editModalElement = document.getElementById("editStudentModal");
const editModal = new bootstrap.Modal(editModalElement);
const editForm = document.getElementById("editStudentForm");

function openEditModal(student) {
    document.getElementById("editStudentId").value = student.student_id;
    document.getElementById("editName").value = student.name;
    document.getElementById("editAge").value = student.age;
    document.getElementById("editEmail").value = student.email;
    document.getElementById("editRoll").value = student.roll;
    editModal.show();
}

editForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const studentId = document.getElementById("editStudentId").value;
    const updatedStudent = {
        name: document.getElementById("editName").value.trim(),
        age: Number.parseInt(document.getElementById("editAge").value, 10),
        email: document.getElementById("editEmail").value.trim(),
        roll: document.getElementById("editRoll").value.trim()
    };

    const response = await fetch(`http://127.0.0.1:8000/student/${studentId}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(updatedStudent)
    });

    if (response.ok) {
        alert("Student updated successfully");
        editModal.hide();
        loadStudents();
    } else {
        alert("Update failed. Status: " + response.status);
    }
});
const form=document.getElementById("studentForm");
console.log(form);
form.addEventListener("submit",async function(event) {

event.preventDefault();
console.log("Form Submitted");

const student = {
    name: document.getElementById("inputName").value.trim(),
    age: Number.parseInt(document.getElementById("inputAge").value,10),
    email:document.getElementById("inputEmail").value.trim(),
    roll: document.getElementById("inputRoll").value.trim()
};

    const response = await fetch("https://sms-cqlo.onrender.com/student/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(student)
    });

    if(response.ok){
        alert("Student added successfully")
        form.reset();
        loadStudents()
        
    }else{
        alert("Add fail Status:" + response.status)
    }

});

async function loadStudents(){
        const response= await fetch("https://sms-cqlo.onrender.com/student/");
        const students= await response.json();
        const table=document.getElementById("studentTable");
        table.innerHTML="";
        for(const student of students){
            const row=table.insertRow()
            row.insertCell().textContent=student.student_id;
            row.insertCell().textContent=student.name;
            row.insertCell().textContent=student.age;
            row.insertCell().textContent=student.email;
            row.insertCell().textContent=student.roll
            

            // delete a student by ID 
            const actionCell=row.insertCell();
            const deleteBtn=document.createElement("button");
            deleteBtn.type="button";
            deleteBtn.className="btn btn-danger btn-sm";
            deleteBtn.textContent="Delete";
            deleteBtn.addEventListener("click",()=>deleteStudent(student.student_id));
            actionCell.appendChild(deleteBtn);
            // Update a student by ID
            const editBtn =document.createElement("button");
            editBtn.type="button";
            editBtn.className="btn btn-warning btn-sm me-1";
            editBtn.textContent="Edit";
            editBtn.addEventListener("click",()=> openEditModal(student));
            actionCell.appendChild(editBtn);
        }

    }

  loadStudents();

  async function deleteStudent(student_id){
    if(!confirm(`Are you sure you want to delete student #${student_id}?`)) return;
    
    const response= await fetch(`http://127.0.0.1:8000/student/${student_id}`,{
        method:"DELETE"
    });

    
    if (response.ok){
        alert("Student deleted successfully");
        loadStudents();
        }else{
            alert("Delete failed.status: " + response.status);
        }
  }

  const editModalElement=document.getElementById("editStudentModal");
  const editModal=new bootstrap.Modal(editModalElement);
  const editForm=document.getElementById("editStudentform");

  function openEditModal(student){
    //document.getElementById("editStudentId").value=student.student_id;
    document.getElementById("editName").value=student.name;
    document.getElementById("editAge").value=student.age;
    document.getElementById("editEmail").value=student.email;
    //document.getElementById("editRoll").value=student.roll;
    editModal.show();
  }
  



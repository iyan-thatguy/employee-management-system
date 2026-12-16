
const API_URL = "/employees";

const form = document.getElementById("employee-form");
const employeeList = document.getElementById("employee-list");
const message = document.getElementById("message");

let employees = [];
let editingId = null;


// Display messages
function showMessage(text, isError = false) {
    message.textContent = text;
    message.style.color = isError ? "red" : "green";
}


// Load employees
async function loadEmployees() {
    try {
        const response = await fetch(API_URL);

        if (!response.ok) {
            throw new Error("Failed to load employees");
        }

        employees = await response.json();

        document.getElementById("total-employees").textContent =
            employees.length;

        displayEmployees(employees);

    } catch (error) {
        showMessage(error.message, true);
    }
}


// Display employee records
function displayEmployees(data) {
    employeeList.innerHTML = "";

    data.forEach(employee => {
        const row = document.createElement("tr");

        const values = [
            employee.emp_id,
            employee.name,
            employee.department,
            employee.salary
        ];

        values.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        const actions = document.createElement("td");

        const editButton = document.createElement("button");
        editButton.textContent = "Edit";
        editButton.className = "edit-btn";
        editButton.onclick = () => editEmployee(employee);

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.className = "delete-btn";
        deleteButton.onclick = () => deleteEmployee(employee.emp_id);

        actions.append(editButton, deleteButton);
        row.appendChild(actions);

        employeeList.appendChild(row);
    });
}


// Add or update employee
form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const employee = {
        emp_id: Number(document.getElementById("emp_id").value),
        name: document.getElementById("name").value.trim(),
        department: document.getElementById("department").value.trim(),
        salary: Number(document.getElementById("salary").value)
    };

    try {
        const url = editingId
            ? `${API_URL}/${editingId}`
            : API_URL;

        const method = editingId ? "PUT" : "POST";

        const response = await fetch(url, {
            method: method,
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(employee)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Operation failed");
        }

        showMessage(result.message);

        form.reset();
        editingId = null;

        document.getElementById("emp_id").disabled = false;
        document.getElementById("form-title").textContent = "Add Employee";
        document.getElementById("submit-btn").textContent = "Add Employee";
        document.getElementById("cancel-btn").hidden = true;

        loadEmployees();

    } catch (error) {
        showMessage(error.message, true);
    }
});


// Edit employee
function editEmployee(employee) {
    editingId = employee.emp_id;

    document.getElementById("emp_id").value = employee.emp_id;
    document.getElementById("emp_id").disabled = true;

    document.getElementById("name").value = employee.name;
    document.getElementById("department").value = employee.department;
    document.getElementById("salary").value = employee.salary;

    document.getElementById("form-title").textContent = "Update Employee";
    document.getElementById("submit-btn").textContent = "Update Employee";
    document.getElementById("cancel-btn").hidden = false;
}


// Cancel editing
document.getElementById("cancel-btn").addEventListener("click", function() {
    form.reset();
    editingId = null;

    document.getElementById("emp_id").disabled = false;
    document.getElementById("form-title").textContent = "Add Employee";
    document.getElementById("submit-btn").textContent = "Add Employee";
    this.hidden = true;
});


// Delete employee
async function deleteEmployee(empId) {
    if (!confirm("Are you sure you want to delete this employee?")) {
        return;
    }

    try {
        const response = await fetch(`${API_URL}/${empId}`, {
            method: "DELETE"
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Delete failed");
        }

        showMessage(result.message);
        loadEmployees();

    } catch (error) {
        showMessage(error.message, true);
    }
}


// Search employees
document.getElementById("search").addEventListener("input", function() {
    const query = this.value.toLowerCase();

    const filtered = employees.filter(employee =>
        employee.name.toLowerCase().includes(query) ||
        employee.department.toLowerCase().includes(query) ||
        String(employee.emp_id).includes(query)
    );

    displayEmployees(filtered);
});


// Load employees when page opens
loadEmployees();

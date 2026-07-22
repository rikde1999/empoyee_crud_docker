const API = "/api/employees/";

const form = document.getElementById("employee-form");
const idField = document.getElementById("employee-id");
const nameField = document.getElementById("name");
const salaryField = document.getElementById("salary");
const submitBtn = document.getElementById("submit-btn");
const cancelBtn = document.getElementById("cancel-btn");
const errorEl = document.getElementById("error");
const rowsEl = document.getElementById("employee-rows");

function showError(message) {
  errorEl.textContent = message;
  errorEl.hidden = false;
}

function clearError() {
  errorEl.hidden = true;
}

function resetForm() {
  form.reset();
  idField.value = "";
  submitBtn.textContent = "Add";
  cancelBtn.hidden = true;
}

async function loadEmployees() {
  const res = await fetch(API);
  const employees = await res.json();
  rowsEl.innerHTML = "";
  for (const emp of employees) {
    const tr = document.createElement("tr");

    const nameTd = document.createElement("td");
    nameTd.textContent = emp.name;

    const salaryTd = document.createElement("td");
    salaryTd.textContent = emp.salary;

    const actionsTd = document.createElement("td");

    const editBtn = document.createElement("button");
    editBtn.textContent = "Edit";
    editBtn.className = "edit-btn";
    editBtn.addEventListener("click", () => startEdit(emp));

    const deleteBtn = document.createElement("button");
    deleteBtn.textContent = "Delete";
    deleteBtn.addEventListener("click", () => deleteEmployee(emp.id));

    actionsTd.append(editBtn, deleteBtn);
    tr.append(nameTd, salaryTd, actionsTd);
    rowsEl.appendChild(tr);
  }
}

function startEdit(emp) {
  idField.value = emp.id;
  nameField.value = emp.name;
  salaryField.value = emp.salary;
  submitBtn.textContent = "Save";
  cancelBtn.hidden = false;
}

async function deleteEmployee(id) {
  clearError();
  const res = await fetch(API + id + "/", { method: "DELETE" });
  if (!res.ok) {
    showError("Could not delete employee " + id);
    return;
  }
  loadEmployees();
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  clearError();

  const payload = { name: nameField.value, salary: salaryField.value };
  const id = idField.value;
  const url = id ? API + id + "/" : API;
  const method = id ? "PUT" : "POST";

  const res = await fetch(url, {
    method,
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  if (!res.ok) {
    const data = await res.json().catch(() => ({}));
    showError(JSON.stringify(data));
    return;
  }

  resetForm();
  loadEmployees();
});

cancelBtn.addEventListener("click", resetForm);

loadEmployees();

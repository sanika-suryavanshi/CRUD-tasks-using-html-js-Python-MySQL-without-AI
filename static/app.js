const form = document.querySelector("#crud-form");
const userId = document.querySelector("#user-id");
const firstName = document.querySelector("#firstName");
const lastName = document.querySelector("#lastName");
const emailId = document.querySelector("#emailId");
const password = document.querySelector("#password");
const usersElement = document.querySelector("#users");
const message = document.querySelector("#message");
const formTitle = document.querySelector("#form-title");
const saveButton = document.querySelector("#save-button");
const cancelButton = document.querySelector("#cancel-button");
const apiBase = window.location.protocol === "file:"
  ? "http://127.0.0.1:8000"
  : "";

function showMessage(text, type = "") {
  message.textContent = text;
  message.className = type;
}

async function api(url, options = {}) {
  const response = await fetch(`${apiBase}${url}`, options);
  console.log("API URL => ",`${apiBase}${url}`);
  console.log("RESPONSE => ",response.statusText);

  const data = await response.json();
  if (!response.ok) {
    throw new Error(data.detail || data.message || "Request failed");
  }
  return data;
}

async function loadUsers() {
  try {
    const result = await api("/api/users");
    usersElement.innerHTML = "";

    result.data.forEach((user) => {
      const row = document.createElement("tr");
      row.innerHTML = `
        <td>${user.id}</td>
        <td>${escapeHtml(user.firstName)}</td>
        <td>${escapeHtml(user.lastName)}</td>
        <td>${escapeHtml(user.emailId)}</td>
        <td>
          <button class="secondary edit" data-id="${user.id}">Edit</button>
          <button class="danger delete" data-id="${user.id}">Delete</button>
        </td>`;
      usersElement.append(row);
    });
  } catch (error) {
    showMessage(error.message, "error");
  }
}

function escapeHtml(value) {
  const element = document.createElement("div");
  element.textContent = value;
  return element.innerHTML;
}

function resetForm() {
  form.reset();
  userId.value = "";
  formTitle.textContent = "Add User";
  saveButton.textContent = "Create User";
  cancelButton.hidden = true;
  password.required = true;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const id = userId.value;
  const body = {
    firstName: firstName.value.trim(),
    lastName: lastName.value.trim(),
    emailId: emailId.value.trim(),
  };

  if (password.value) {
    body.password = password.value;
  }

  if (!id) {
    body.password = password.value;
  }

  try {
    await api(id ? `/api/users/${id}` : "/api/users", {
      method: id ? "PUT" : "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    showMessage(id ? "User updated." : "User created.", "success");
    resetForm();
    await loadUsers();
  } catch (error) {
    showMessage(error.message, "error");
  }
});

usersElement.addEventListener("click", async (event) => {
  const editButton = event.target.closest(".edit");
  const deleteButton = event.target.closest(".delete");

  if (editButton) {
    try {
      const result = await api(`/api/users/${editButton.dataset.id}`);
      userId.value = result.data.id;
      firstName.value = result.data.firstName;
      lastName.value = result.data.lastName;
      emailId.value = result.data.emailId;
      password.value = "";
      password.required = false;
      formTitle.textContent = "Edit User";
      saveButton.textContent = "Update User";
      cancelButton.hidden = false;
      document.querySelector("#user-form").scrollIntoView({ behavior: "smooth" });
    } catch (error) {
      showMessage(error.message, "error");
    }
  }

  if (deleteButton && confirm("Delete this user?")) {
    try {
      await api(`/api/users/${deleteButton.dataset.id}`, { method: "DELETE" });
      showMessage("User deleted.", "success");
      resetForm();
      await loadUsers();
    } catch (error) {
      showMessage(error.message, "error");
    }
  }
});

cancelButton.addEventListener("click", resetForm);
resetForm();
loadUsers();

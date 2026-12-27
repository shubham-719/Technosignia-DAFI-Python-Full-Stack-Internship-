// Initial state using ES6 array of objects
let tasks = [
  { id: 1, title: "Practice DOM querySelector & events", category: "Frontend", completed: true },
  { id: 2, title: "Implement map, filter, and reduce", category: "JavaScript", completed: false },
  { id: 3, title: "Fetch JSON data with async/await", category: "API", completed: false }
];

let currentFilter = "all";
let searchQuery = "";

// DOM Element References
const taskForm = document.getElementById("taskForm");
const taskTitleInput = document.getElementById("taskTitle");
const taskCategorySelect = document.getElementById("taskCategory");
const searchInput = document.getElementById("searchInput");
const filterButtons = document.getElementById("filterButtons");
const taskList = document.getElementById("taskList");
const totalCountEl = document.getElementById("totalCount");
const completedCountEl = document.getElementById("completedCount");
const pendingCountEl = document.getElementById("pendingCount");
const fetchUsersBtn = document.getElementById("fetchUsersBtn");
const apiStatus = document.getElementById("apiStatus");
const userGrid = document.getElementById("userGrid");

// Render dynamic list using filter() and map()
function renderTasks() {
  const filteredTasks = tasks
    .filter((task) => {
      if (currentFilter === "completed") return task.completed;
      if (currentFilter === "pending") return !task.completed;
      return true;
    })
    .filter((task) =>
      task.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
      task.category.toLowerCase().includes(searchQuery.toLowerCase())
    );

  // Update stats using reduce()
  const stats = tasks.reduce(
    (acc, task) => {
      acc.total += 1;
      if (task.completed) acc.completed += 1;
      else acc.pending += 1;
      return acc;
    },
    { total: 0, completed: 0, pending: 0 }
  );

  totalCountEl.textContent = stats.total;
  completedCountEl.textContent = stats.completed;
  pendingCountEl.textContent = stats.pending;

  if (filteredTasks.length === 0) {
    taskList.innerHTML = `<li class="task-item">No matching tasks found.</li>`;
    return;
  }

  taskList.innerHTML = filteredTasks
    .map(
      ({ id, title, category, completed }) => `
      <li class="task-item ${completed ? "done" : ""}" data-id="${id}">
        <div>
          <span class="task-text">${title}</span>
          <span class="badge">${category}</span>
        </div>
        <div class="item-actions">
          <button type="button" class="btn btn-toggle" data-action="toggle" data-id="${id}">
            ${completed ? "Undo" : "Complete"}
          </button>
          <button type="button" class="btn btn-delete" data-action="delete" data-id="${id}">
            Delete
          </button>
        </div>
      </li>
    `
    )
    .join("");
}

// Form submission event
taskForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const title = taskTitleInput.value.trim();
  if (!title) return;

  const newTask = {
    id: Date.now(),
    title,
    category: taskCategorySelect.value,
    completed: false
  };

  tasks = [newTask, ...tasks]; // Spread operator
  taskForm.reset();
  renderTasks();
});

// Event delegation for toggle and delete button clicks
taskList.addEventListener("click", (event) => {
  const button = event.target.closest("button");
  if (!button) return;

  const id = Number(button.dataset.id);
  const { action } = button.dataset;

  if (action === "toggle") {
    tasks = tasks.map((task) =>
      task.id === id ? { ...task, completed: !task.completed } : task
    );
  } else if (action === "delete") {
    tasks = tasks.filter((task) => task.id !== id);
  }

  renderTasks();
});

// Live search input event
searchInput.addEventListener("input", (event) => {
  searchQuery = event.target.value;
  renderTasks();
});

// Filter button click events
filterButtons.addEventListener("click", (event) => {
  const btn = event.target.closest("button[data-filter]");
  if (!btn) return;

  currentFilter = btn.dataset.filter;
  document.querySelectorAll(".btn-filter").forEach((b) => b.classList.remove("active"));
  btn.classList.add("active");
  renderTasks();
});

// Async/Await + Fetch API on button click
fetchUsersBtn.addEventListener("click", async () => {
  apiStatus.textContent = "Loading users from JSONPlaceholder API...";
  userGrid.innerHTML = "";

  try {
    const response = await fetch("https://jsonplaceholder.typicode.com/users?_limit=6");
    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }

    const users = await response.json();
    apiStatus.textContent = `Loaded ${users.length} users successfully.`;

    userGrid.innerHTML = users
      .map(
        ({ name, email, company: { name: companyName }, address: { city } }) => `
        <article class="user-card">
          <h3>${name}</h3>
          <p>${email}</p>
          <p><strong>City:</strong> ${city}</p>
          <p><strong>Company:</strong> ${companyName}</p>
        </article>
      `
      )
      .join("");
  } catch (error) {
    apiStatus.textContent = `Failed to load users: ${error.message}`;
  }
});

// Initial render
renderTasks();

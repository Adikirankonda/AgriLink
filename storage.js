// storage.js

// Helper: safely parse JSON
function safeParse(key) {
  try {
    return JSON.parse(localStorage.getItem(key)) || [];
  } catch (e) {
    console.error("Error reading from localStorage:", e);
    return [];
  }
}

// Get all users
function getUsers() {
  return safeParse("users");
}

// Save user on signup (with duplicate check)
async function saveUser(user) {
  let users = getUsers();

  // Hash password before saving
  user.password = await hashPassword(user.password);

  // Prevent duplicate usernames for same type
  if (users.some(u => u.username.toLowerCase() === user.username.toLowerCase() && u.type === user.type)) {
    alert("User already exists with this username and type!");
    return false;
  }

  users.push(user);
  localStorage.setItem("users", JSON.stringify(users));
  return true;
}

// Authenticate user
async function authenticate(username, password, type) {
  let users = getUsers();
  const hashedPassword = await hashPassword(password);

  return users.find(
    u => u.username.toLowerCase() === username.toLowerCase() &&
         u.password === hashedPassword &&
         u.type === type
  );
}

// Save logged in user
function setLoggedInUser(user) {
  localStorage.setItem("loggedInUser", JSON.stringify(user));
}

// Get logged in user
function getLoggedInUser() {
  try {
    return JSON.parse(localStorage.getItem("loggedInUser"));
  } catch (e) {
    console.error("Error reading loggedInUser:", e);
    return null;
  }
}

// Logout
function logout() {
  localStorage.removeItem("loggedInUser");
  window.location.href = "login.html";
}

// Password hashing (SHA-256)
async function hashPassword(password) {
  const msgUint8 = new TextEncoder().encode(password);
  const hashBuffer = await crypto.subtle.digest("SHA-256", msgUint8);
  return Array.from(new Uint8Array(hashBuffer))
              .map(b => b.toString(16).padStart(2, '0'))
              .join('');
}

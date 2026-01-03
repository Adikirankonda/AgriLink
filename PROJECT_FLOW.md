# 🔄 Project Flow - KrishiMitra

## User Flow Sequence

### 1. **Entry Point → Sign Up** 
**File:** `welcome.html` (or redirect to `signup.html`)

- User lands on welcome page
- Two options: "Get Started" (Sign Up) or "Login"
- New users click "Get Started" → goes to `signup.html`

### 2. **Sign Up Page**
**File:** `signup.html`

- User fills registration form:
  - Username, Password, Farmer Name
  - Gender, Contact, Email
  - Village, District, State
  - Land Size, User Type
- On successful signup:
  - Data saved to localStorage
  - Redirects to `login.html`
  - Shows success message

### 3. **Login Page**
**File:** `login.html`

- User enters username and password
- System authenticates using `storage.js`
- On successful login:
  - User data saved to session
  - Redirects to `index.html` (Dashboard)
- "Remember me" option available
- Link to signup if new user

### 4. **Main Dashboard**
**File:** `index.html`

**Features Available:**
- **AI Crop Prediction** → Links to `crop.html`
- **Government Schemes** → Links to `schemes.html`
- **Seed Market Prices** → Links to `market.html`

**Dashboard Shows:**
- Welcome message with user name
- User profile info (avatar, location)
- Quick stats (crop varieties, schemes, prices, accuracy)
- Three main feature cards
- How it works section

**Authentication:**
- Checks if user is logged in
- If not logged in → redirects to `login.html`
- Logout button available

### 5. **Feature Pages** (All Protected)

#### **Crop Prediction** (`crop.html`)
- AI-powered crop recommendation
- Input: N, P, K, pH, Temperature, Humidity, Rainfall
- Output: Recommended crop, fertilizer, pesticide
- Requires authentication

#### **Government Schemes** (`schemes.html`)
- Check eligibility for schemes
- Input: Name, Land, Income, Category
- Output: List of eligible schemes with links
- Requires authentication

#### **Seed Market Prices** (`market.html`)
- View current seed prices
- Search, filter, and sort functionality
- 30+ crops across 5 categories
- Requires authentication

## 🔐 Authentication Flow

```
Not Logged In → welcome.html → signup.html → login.html → index.html
                                                      ↓
                                              (Already logged in)
                                                      ↓
                                              index.html (Dashboard)
```

## 📁 File Structure

```
agrilink-html-css/
├── welcome.html          # Entry point (optional)
├── signup.html          # Step 1: User registration
├── login.html           # Step 2: User authentication
├── index.html           # Step 3: Main dashboard
├── crop.html            # Feature: Crop prediction
├── schemes.html         # Feature: Government schemes
├── market.html          # Feature: Seed prices
├── storage.js           # Authentication & data storage
└── static/
    └── script.js        # Frontend API integration
```

## 🚀 Starting the Application

### Option 1: Direct Entry
1. Open `signup.html` in browser
2. Complete signup → redirects to login
3. Login → redirects to dashboard

### Option 2: Welcome Page
1. Open `welcome.html` in browser
2. Click "Get Started" → signup
3. Complete signup → login
4. Login → dashboard

### Option 3: Already Registered
1. Open `login.html` directly
2. Enter credentials
3. Login → dashboard

## 🔒 Security Features

- **Password Hashing:** SHA-256 encryption
- **Session Management:** localStorage for logged-in user
- **Protected Routes:** All feature pages check authentication
- **Auto-redirect:** Unauthenticated users sent to login

## 📝 User Data Storage

**localStorage Keys:**
- `users` - Array of all registered users
- `loggedInUser` - Current logged-in user data
- `krishiUser` - Remember me credentials (optional)

## 🎯 Navigation Flow

```
Dashboard (index.html)
    ├── Crop Prediction (crop.html)
    ├── Government Schemes (schemes.html)
    └── Seed Market Prices (market.html)

All pages have:
- Back to Dashboard link
- Logout button
- User profile display
```

## ✅ Testing the Flow

1. **Test Signup:**
   - Open `signup.html`
   - Fill form and submit
   - Should redirect to `login.html`

2. **Test Login:**
   - Open `login.html`
   - Enter credentials from signup
   - Should redirect to `index.html`

3. **Test Dashboard:**
   - Should show user info
   - All three feature cards clickable
   - Logout works

4. **Test Protected Pages:**
   - Try accessing `crop.html` without login
   - Should redirect to `login.html`

5. **Test Logout:**
   - Click logout from dashboard
   - Should redirect to `login.html`
   - Try accessing dashboard again
   - Should redirect to login

---

**Flow is now complete and functional!** 🎉


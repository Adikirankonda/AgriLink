# 🔧 Step-by-Step: Fix "Backend Server Not Detected" Error

## 📋 What This Error Means

The frontend (your HTML page) is trying to connect to the backend API server, but the server is not running. You need to start the Python backend server first.

---

## ✅ Step-by-Step Solution

### **STEP 1: Open Command Prompt**

**Method A:**
1. Press `Windows Key + R` on your keyboard
2. Type `cmd` in the box
3. Press `Enter`

**Method B:**
1. Click the Start button (Windows icon)
2. Type "Command Prompt" or "cmd"
3. Click on "Command Prompt"

**Method C:**
1. Press `Windows Key + X`
2. Select "Windows PowerShell" or "Command Prompt"

---

### **STEP 2: Navigate to Your Project Folder**

In the Command Prompt window, type this command and press Enter:

```bash
cd C:\Users\24pa1\Desktop\agrilink-html-css
```

**What to expect:**
- The prompt should change to show your folder path
- You should see something like: `C:\Users\24pa1\Desktop\agrilink-html-css>`

**If you get "The system cannot find the path":**
- Check that the folder path is correct
- Make sure the folder name is exactly `agrilink-html-css`

---

### **STEP 3: Verify Python is Installed**

Type this command and press Enter:

```bash
python --version
```

**Expected output:**
- `Python 3.x.x` (any version 3.8 or higher)

**If you get "python is not recognized":**
- Python is not installed or not in PATH
- **Solution:** Install Python from https://www.python.org/downloads/
- During installation, **CHECK** the box "Add Python to PATH"
- Then restart Command Prompt and try again

---

### **STEP 4: Install Dependencies (If Not Done)**

Type this command and press Enter:

```bash
pip install -r requirements.txt
```

**What to expect:**
- You'll see packages being downloaded and installed
- Wait until it finishes (may take 1-2 minutes)
- You should see "Successfully installed..." messages

**If you get errors:**
- Make sure you're in the correct folder (Step 2)
- Try: `python -m pip install -r requirements.txt`

---

### **STEP 5: Train the Model (If Not Done)**

Type this command and press Enter:

```bash
python train_model.py
```

**What to expect:**
- You'll see progress messages
- Should see: "✓ Model saved successfully!"
- This creates the `model.pkl` file

**If you get "File not found" error:**
- Make sure `Crop_recommendation.csv` exists in the folder
- Check you're in the correct directory

---

### **STEP 6: Start the Backend Server**

Now start the server. You have two options:

#### **Option A: FastAPI (Recommended)**

Type this command and press Enter:

```bash
python api.py
```

**Expected output:**
```
Model and recommendations loaded successfully!
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

#### **Option B: Flask**

Type this command and press Enter:

```bash
python app.py
```

**Expected output:**
```
Model loaded successfully!
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

---

### **STEP 7: Keep the Command Prompt Window Open**

**IMPORTANT:**
- **DO NOT CLOSE** the Command Prompt window
- The server must keep running
- If you close it, the server stops and the error will come back

**Minimize it if needed, but don't close it!**

---

### **STEP 8: Verify Server is Running**

Open a new browser tab and visit:

**For FastAPI:**
```
http://localhost:8000/docs
```

**For Flask:**
```
http://localhost:5000
```

**What to expect:**
- FastAPI: You should see an interactive API documentation page
- Flask: You should see a response or your app

**If you see the API docs/page:** ✅ Server is running correctly!

**If you get "This site can't be reached":**
- Go back to Step 6 and make sure the server started
- Check for any error messages in Command Prompt

---

### **STEP 9: Go Back to Your Frontend**

1. Go back to the tab with `crop.html` or `index.html`
2. **Refresh the page** (Press `F5` or click the refresh button)
3. The error message should now be **GONE** ✅

---

## 🎯 Quick Checklist

Before starting the server, make sure:

- [ ] Command Prompt is open
- [ ] You're in the correct folder: `C:\Users\24pa1\Desktop\agrilink-html-css`
- [ ] Python is installed (`python --version` works)
- [ ] Dependencies are installed (`pip install -r requirements.txt`)
- [ ] Model is trained (`model.pkl` file exists)
- [ ] Server is started (`python api.py` or `python app.py`)
- [ ] Command Prompt window is still open (server running)
- [ ] Browser can access http://localhost:8000/docs
- [ ] Frontend page is refreshed

---

## 🆘 Troubleshooting Common Errors

### Error: "python is not recognized"

**Problem:** Python is not installed or not in PATH

**Solution:**
1. Download Python from: https://www.python.org/downloads/
2. Run the installer
3. **IMPORTANT:** Check the box "Add Python to PATH" during installation
4. Restart Command Prompt
5. Try `python --version` again

---

### Error: "Module not found" or "No module named..."

**Problem:** Dependencies are not installed

**Solution:**
```bash
pip install -r requirements.txt
```

If that doesn't work:
```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

---

### Error: "Model not loaded" or "FileNotFoundError: model.pkl"

**Problem:** Model hasn't been trained yet

**Solution:**
```bash
python train_model.py
```

Wait for it to finish and show "Model saved successfully!"

---

### Error: "Port already in use" or "Address already in use"

**Problem:** Another program is using port 8000 or 5000

**Solution 1:** Close other Python processes
- Open Task Manager (Ctrl + Shift + Esc)
- Find any other `python.exe` processes
- End those processes
- Try starting the server again

**Solution 2:** Use a different port
- Edit `api.py` and change port 8000 to 8001
- Update `static/script.js` to use port 8001

---

### Error: "Connection refused" or "Cannot reach server"

**Problem:** Server is not running or firewall is blocking

**Solution:**
1. Make sure Step 6 was completed (server is running)
2. Check Windows Firewall:
   - Go to Windows Security → Firewall
   - Allow Python through firewall
3. Make sure the Command Prompt window is still open

---

### Server starts but frontend still shows error

**Problem:** Frontend is trying wrong port or URL

**Solution:**
1. Check which server you started:
   - FastAPI = port 8000
   - Flask = port 5000

2. Open `static/script.js`
3. Make sure line 2 matches your server:
   ```javascript
   const API_URL = "http://localhost:8000"; // For FastAPI
   // OR
   const API_URL = "http://localhost:5000"; // For Flask
   ```

4. Save the file
5. Refresh your browser (hard refresh: Ctrl + F5)

---

## 📝 Complete Command Sequence

Copy and paste these commands **one by one** in Command Prompt:

```bash
# 1. Go to project folder
cd C:\Users\24pa1\Desktop\agrilink-html-css

# 2. Check Python
python --version

# 3. Install dependencies (if needed)
pip install -r requirements.txt

# 4. Train model (if needed)
python train_model.py

# 5. Start server
python api.py
```

**Then keep the window open and refresh your browser!**

---

## 💡 Pro Tips

1. **Keep Command Prompt open:** The server only runs while the window is open
2. **Check the port:** Make sure frontend and backend use the same port
3. **Hard refresh:** Use Ctrl + F5 to clear browser cache
4. **Test API first:** Always check http://localhost:8000/docs before using frontend
5. **One server at a time:** Don't run both `api.py` and `app.py` simultaneously

---

## ✅ Success Indicators

You'll know it's working when:

1. ✅ Command Prompt shows "Uvicorn running on http://0.0.0.0:8000"
2. ✅ Browser can access http://localhost:8000/docs
3. ✅ No error message on your frontend page
4. ✅ You can submit the crop prediction form successfully

---

**Follow these steps exactly, and your backend server will be running!** 🚀


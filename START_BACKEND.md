# 🚀 How to Start the Backend Server

## Quick Start

### Option 1: FastAPI (Recommended)

1. **Open Terminal/Command Prompt**
   - Press `Win + R`, type `cmd` and press Enter
   - Or search for "Command Prompt" or "PowerShell"

2. **Navigate to Project Folder**
   ```bash
   cd C:\Users\24pa1\Desktop\agrilink-html-css
   ```

3. **Start the Server**
   ```bash
   python api.py
   ```

4. **Wait for Success Message**
   You should see:
   ```
   Model and recommendations loaded successfully!
   INFO:     Uvicorn running on http://0.0.0.0:8000
   ```

5. **Keep Terminal Open**
   - Don't close the terminal window
   - The server must keep running

### Option 2: Flask

1. **Open Terminal/Command Prompt**

2. **Navigate to Project Folder**
   ```bash
   cd C:\Users\24pa1\Desktop\agrilink-html-css
   ```

3. **Start the Server**
   ```bash
   python app.py
   ```

4. **Wait for Success Message**
   You should see:
   ```
   Model loaded successfully!
    * Running on http://127.0.0.1:5000
   ```

5. **Update Frontend (if using Flask)**
   - Open `static/script.js`
   - Change line 2 to: `const API_URL = "http://localhost:5000";`

## ✅ Verify Server is Running

1. **Open Browser**
2. **Visit API Documentation:**
   - FastAPI: http://localhost:8000/docs
   - Flask: http://localhost:5000 (if you added a test route)

3. **If you see the API docs or get a response, the server is working!**

## 🔧 Troubleshooting

### Error: "python is not recognized"
**Solution:** Python is not installed or not in PATH
- Install Python from: https://www.python.org/downloads/
- During installation, check "Add Python to PATH"

### Error: "Module not found"
**Solution:** Install dependencies
```bash
pip install -r requirements.txt
```

### Error: "Model not loaded"
**Solution:** Train the model first
```bash
python train_model.py
```

### Error: "Port already in use"
**Solution:** Another program is using the port
- Close other Python processes
- Or change the port in `api.py` or `app.py`

### Server starts but connection still fails
**Solutions:**
1. Check if firewall is blocking Python
2. Make sure you're using the correct URL in `static/script.js`
3. Try accessing http://localhost:8000/docs directly in browser

## 📝 Step-by-Step Example

Here's exactly what to do:

```bash
# 1. Open Command Prompt (Win + R, type "cmd")

# 2. Go to your project
cd C:\Users\24pa1\Desktop\agrilink-html-css

# 3. Check if Python is installed
python --version

# 4. Install dependencies (if not done)
pip install -r requirements.txt

# 5. Train the model (if not done)
python train_model.py

# 6. Start the server
python api.py

# 7. Keep this window open!
# Now open crop.html in your browser
```

## 🎯 Quick Checklist

- [ ] Python is installed (`python --version` works)
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Model trained (`python train_model.py` created `model.pkl`)
- [ ] Server started (`python api.py` shows "running on...")
- [ ] Browser can access http://localhost:8000/docs
- [ ] Frontend URL matches backend port in `static/script.js`

## 💡 Pro Tip

**Keep the terminal window open!** The server only runs while the terminal is open. If you close it, the server stops.

To run in background (Windows):
- Use PowerShell: `Start-Process python -ArgumentList "api.py"`

---

**Once the server is running, refresh your browser and the connection error should be gone!** ✅


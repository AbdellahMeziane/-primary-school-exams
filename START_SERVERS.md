# How to Start the Application

## Backend Status
✅ **Backend is currently running at http://localhost:8000**

## Frontend Setup

Since npm is not in your system PATH, please follow these steps:

### Option 1: Add Node.js to PATH (Recommended)
1. Find where Node.js is installed (usually `C:\Program Files\nodejs\` or `C:\Users\YourName\AppData\Roaming\npm`)
2. Add it to your system PATH:
   - Open System Properties → Environment Variables
   - Add Node.js installation path to PATH
   - Restart your terminal

### Option 2: Use Full Path to npm
If Node.js is installed, you can use the full path:
```powershell
cd frontend
& "C:\Program Files\nodejs\npm.cmd" install
& "C:\Program Files\nodejs\npm.cmd" run dev
```

### Option 3: Install Node.js
If Node.js is not installed:
1. Download from https://nodejs.org/
2. Install it
3. Restart your terminal
4. Then run:
```powershell
cd frontend
npm install
npm run dev
```

## Quick Start (Once npm is available)

### Backend (Already Running)
The backend server is running at: **http://localhost:8000**

### Frontend
```powershell
cd frontend
npm install
npm run dev
```

The frontend will be available at: **http://localhost:5173**

## Access the Application
Once both servers are running:
- Open your browser and go to: **http://localhost:5173**
- The backend API is available at: **http://localhost:8000**

## Seed Sample Data
To add sample exams to the database:
```powershell
cd backend
.\venv\Scripts\Activate.ps1
python -m app.seed_data
```

Note: The seed script may show encoding warnings, but it should still work.

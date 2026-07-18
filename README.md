# Survey Report Maker

Survey Report Maker is an AI-powered application that extracts data from your Insurance Policy, Registration Certificate (RC), and Driving License to instantly generate a comprehensive, AI-analyzed survey report in DOCX format.

This project consists of two parts:
- **Backend:** A Python FastAPI application that handles AI extraction and document generation.
- **Frontend:** A Next.js (React) application with a beautiful Tailwind CSS interface.

## Prerequisites

Before you begin, ensure you have the following installed on your machine:
- **Python 3.8+** (for the backend)
- **Node.js 18+ & npm** (for the frontend)

---

## 🛠️ Installation & Setup

### 1. Setting up the Backend

The backend is built with FastAPI and requires Python to run.

1. Open a terminal and navigate to the `Backend` folder:
   ```bash
   cd Backend
   ```

2. (Optional but recommended) Create a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

4. Environment Variables:
   If your backend uses an AI service (like Gemini), ensure you create a `.env` file in the `Backend` directory and add your API keys.
   ```env
   # Example .env file
   GEMINI_API_KEY=your_api_key_here
   ```

5. Start the backend server:
   ```bash
   uvicorn app:app --reload --port 8000
   ```
   *The backend will now be running at `http://localhost:8000`.*

---

### 2. Setting up the Frontend

The frontend is a modern web app built using Next.js.

1. Open a **new** terminal window and navigate to the frontend directory:
   ```bash
   cd Frontend/my-app
   ```

2. Install the necessary Node dependencies:
   ```bash
   npm install
   ```

3. Start the frontend development server:
   ```bash
   npm run dev
   ```
   *The frontend will now be accessible at `http://localhost:3000`.*

---

## 🚀 How to Use

1. Ensure **both** the backend and frontend servers are running simultaneously.
2. Open your web browser and go to `http://localhost:3000`.
3. Upload your documents:
   - **Insurance Policy** (PDF/Image)
   - **Registration Certificate** (PDF/Image)
   - **Driving License** (PDF/Image)
4. Click on **Generate Survey Report**.
5. Wait for the AI to process the documents. Once finished, a `Survey_Report.docx` file will automatically download to your computer!

## Troubleshooting

- **CORS Errors / Fetch Failed:** Ensure the backend is running on port 8000. The frontend is hardcoded to make requests to `http://localhost:8000`.
- **Port already in use:** If port 3000 or 8000 is occupied, you can change the ports but remember to update the fetch URL in the frontend (`Frontend/my-app/app/page.tsx`) and the CORS settings in the backend (`Backend/app.py`).

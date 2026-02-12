# NYU Course Search

An intelligent course search engine for NYU students that implements semantic search to understand the meaning of your search query, not just keywords. It integrates real-time schedule data from NYU Albert.

## Features

*   **🔍 Semantic Search**: Uses vector embeddings (`all-mpnet-base-v2`) to find courses by meaning.
    *   *Example*: Searching "coding for beginners" finds "Introduction to Computer Science".
*   **📅 Real-Time Schedule**: Fetches live section times, instructors, and status for **Spring 2026**.
*   **🔒 Private & Local**: Runs entirely on your machine. No data leaves your computer.

## Tech Stack

*   **Frontend**: Next.js 14, React, Tailwind CSS
*   **Backend**: Python FastAPI, Sentence-Transformers
*   **Data**: NYU Bulletins (Scraped), NYU Albert (API)

## Getting Started

### Prerequisites

*   Node.js & npm
*   Python 3.9+

### Installation

1.  **Clone the repo**
    ```bash
    git clone https://github.com/gswon/nyu-course-search.git
    cd nyu-course-search
    ```

2.  **Backend Setup**
    ```bash
    cd backend
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```

3.  **Frontend Setup**
    ```bash
    cd frontend
    npm install
    ```

### Running the App

1.  **Start Backend** (Terminal 1)
    ```bash
    cd backend
    source venv/bin/activate
    uvicorn main:app --reload --port 8000
    ```

2.  **Start Frontend** (Terminal 2)
    ```bash
    cd frontend
    npm run dev
    ```

3.  **Open Browser**
    Visit [http://localhost:3000](http://localhost:3000)

## License

MIT

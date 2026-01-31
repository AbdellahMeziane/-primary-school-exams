# Algerian Primary School Exam Website

A full-stack web application for Algerian primary school students (grades 1-5) to practice exams in Arabic. Features gamification inspired by Duolingo, child-friendly design, and support for all subjects and question types.

## Features

- **Grade Levels**: 1st through 5th grade (المرحلة الأولى إلى الخامسة)
- **Subjects**: Arabic, Mathematics, French, Science, Islamic Education, Social Studies
- **Question Types**: Multiple choice, fill-in-the-blank, true/false
- **Gamification**: Daily streaks, XP system, badges, leaderboard, level progression, hearts system
- **Child-Friendly Design**: Bright colors, playful animations, Arabic RTL support
- **Optional Authentication**: Users can use the app anonymously or create accounts

## Technology Stack

- **Frontend**: Vue.js 3 with Composition API, Vue Router, Pinia
- **Backend**: Python FastAPI
- **Database**: SQLite (development) / PostgreSQL (production)
- **Styling**: Tailwind CSS with custom child-friendly color palette

## Setup Instructions

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
- On Windows: `venv\Scripts\activate`
- On macOS/Linux: `source venv/bin/activate`

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Create a `.env` file (copy from `.env.example`):
```bash
DATABASE_URL=sqlite:///./exams.db
SECRET_KEY=your-secret-key-here-change-in-production
ALGERIAN_API_BASE_URL=https://api.example.com
DEBUG=True
```

6. Run database migrations and seed sample data:
```bash
python -m app.seed_data
```

7. Start the backend server:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

## Project Structure

```
/
├── frontend/          # Vue.js frontend application
│   ├── src/
│   │   ├── components/    # Vue components
│   │   ├── views/        # Page views
│   │   ├── stores/       # Pinia stores
│   │   ├── services/     # API services
│   │   └── utils/        # Utility functions
│   └── package.json
├── backend/           # FastAPI backend application
│   ├── app/
│   │   ├── api/         # API endpoints
│   │   ├── models/      # Database models
│   │   ├── database.py  # Database configuration
│   │   ├── main.py      # FastAPI app
│   │   └── auth.py      # Authentication
│   ├── requirements.txt
│   └── seed_data.py     # Sample data seeder
└── README.md
```

## API Endpoints

### Exams
- `GET /api/exams` - List exams (with optional filters: grade_level, subject, date)
- `GET /api/exams/{exam_id}` - Get specific exam with questions
- `POST /api/exams/{exam_id}/submit` - Submit exam answers
- `GET /api/exams/algerian-api/sync` - Sync exams from Algerian API

### Users (Optional)
- `POST /api/users/register` - Register new user
- `POST /api/users/login` - Login user
- `GET /api/users/profile` - Get user profile (requires auth)

### Gamification
- `GET /api/gamification/stats` - Get user stats
- `POST /api/gamification/complete-exam` - Record exam completion
- `GET /api/gamification/badges` - Get user badges
- `GET /api/gamification/leaderboard` - Get leaderboard

## Usage

1. Start both backend and frontend servers
2. Open `http://localhost:5173` in your browser
3. Select a grade level (1-5)
4. Choose a subject
5. Click "عرض الامتحانات" to see available exams
6. Click on an exam to start
7. Answer questions and submit
8. View your progress in the dashboard

## Features in Detail

### Gamification System

- **XP System**: Earn experience points for completing exams
- **Levels**: Progress through levels based on total XP
- **Streaks**: Maintain daily practice streaks
- **Badges**: Unlock achievements for milestones
- **Hearts**: Limited attempts per day (5 hearts)
- **Leaderboard**: Compete with other students

### Question Types

- **Multiple Choice**: Select from multiple options
- **Fill in the Blank**: Type your answer
- **True/False**: Choose صح (true) or خطأ (false)

### Child-Friendly Design

- Bright, vibrant color palette
- Large, readable Arabic fonts
- Playful animations and transitions
- Responsive design for tablets and desktops
- RTL (Right-to-Left) layout for Arabic

## Development

### Adding New Exams

You can add exams through:
1. The seed script (`backend/app/seed_data.py`)
2. The Algerian API sync endpoint
3. Direct database insertion

### Customizing Colors

Edit `frontend/tailwind.config.js` to customize the color palette.

### Adding New Subjects

Update the `subjects` object in `frontend/src/utils/arabic.js`.

## License

This project is open source and available for educational purposes.

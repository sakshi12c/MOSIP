# OCR Text Extraction and Verification Frontend

React-based web application for OCR text extraction and verification.

## Prerequisites

- Node.js 16.x or higher
- npm or yarn package manager

## Installation

```bash
cd frontend
npm install
```

## Configuration

Create a `.env` file in the frontend directory:

```
VITE_API_URL=http://localhost:8000
```

## Running the Application

```bash
npm run dev
```

The application will be available at: http://localhost:3000

## Building for Production

```bash
npm run build
```

The production build will be created in the `dist` directory.

## Project Structure

```
frontend/
├── src/
│   ├── components/       # Reusable React components
│   ├── pages/            # Page components
│   ├── services/         # API services
│   ├── styles/           # CSS styles
│   ├── App.jsx           # Main app component
│   └── index.js          # Entry point
├── public/               # Static files
└── package.json          # Dependencies
```

## Features

- File upload with drag and drop
- OCR text extraction
- Structured field parsing
- Data verification with confidence scores
- Responsive design
- Real-time feedback

## Technologies Used

- React 18
- React Router for navigation
- Axios for API calls
- Tailwind CSS for styling
- Vite for build tooling
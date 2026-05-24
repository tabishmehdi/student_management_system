# Student Directory Frontend

A beautiful, responsive student directory UI built with Next.js and Tailwind CSS.

## Features

- 🎨 Beautiful gradient UI with Tailwind CSS
- 🔍 Real-time search functionality
- 📱 Fully responsive design
- 🌓 Dark mode support
- 🔄 Loading and error states
- 📊 Shows data source (cache/database)

## Prerequisites

- Node.js (v18 or higher)
- npm or yarn

## Installation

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

4. Open [http://localhost:3000](http://localhost:3000) in your browser.

## Environment Variables

Create a `.env.local` file in the frontend directory to configure the backend API URL:

```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Project Structure

```
frontend/
├── pages/
│   └── index.js          # Main page with student list UI
├── styles/
│   └── globals.css       # Global styles with Tailwind CSS
├── package.json          # Dependencies and scripts
├── tailwind.config.js    # Tailwind CSS configuration
├── postcss.config.js     # PostCSS configuration
└── README.md             # This file
```

## Styling

The project uses Tailwind CSS for styling. Custom component classes are defined in `styles/globals.css`:

- `.student-card` - Card component for each student
- `.btn-primary` - Primary button style
- `.input-field` - Input field style

## API Integration

The frontend fetches student data from the backend API endpoint `/data`. The expected response format:

```json
{
  "data": [
    {
      "id": 1,
      "student_name": "John Doe",
      "student_email": "john@example.com"
    }
  ],
  "source": "database"
}
```

## Building for Production

```bash
npm run build
npm start
```

## Docker

You can also run the frontend using Docker:

```bash
docker build -t student-frontend .
docker run -p 3000:3000 student-frontend
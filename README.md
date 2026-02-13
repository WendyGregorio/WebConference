# Google Cloud Tech Conf Website

A 1-day technical conference informational site built with Python/Flask and vanilla JS/CSS.

## Features
- **Home Page**: Displays current date, location, and full schedule.
- **Talks & Speakers**: 8 technical talks with details and speaker info (linked to LinkedIn).
- **Search & Filter**: Search by title, speaker, or category (Keynote, Cloud, AI, etc.).
- **Premium Design**: Modern UI with glassmorphism, responsive layout, and Google Fonts.

## Setup & Run

### Prerequisites
- Python 3.x installed
- `pip` (Python package manager)

### Installation
1. Clone or download this repository.
2. Navigate to the project directory:
   ```sh
   cd shadow-meteor
   ```
3. Install dependencies:
   ```sh
   py -m pip install flask
   ```

### Running the Application
1. Start the Flask server:
   ```sh
   py app.py
   ```
2. Open your browser and go to:
   [http://127.0.0.1:8080](http://127.0.0.1:8080)

## Customization

### Modifying Content
- **Talks & Speakers**: Edit the `SPEAKERS` and `TALKS` lists in `app.py`.
- **Date & Location**: Update the logic in the `index` route in `app.py`.
- **Styles**: Modify `static/css/style.css` to change the color scheme or layout.

## Project Structure
- `app.py`: Backend logic, data, and routes.
- `templates/`: HTML templates (`base.html`, `index.html`).
- `static/`: Static assets (CSS, JS).

Enjoy the conference! ☁️

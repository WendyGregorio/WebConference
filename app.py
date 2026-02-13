from flask import Flask, render_template, jsonify
from datetime import datetime, timedelta

app = Flask(__name__)

# Dummy Data
SPEAKERS = [
    {"id": 1, "first_name": "Alice", "last_name": "Smith", "linkedin": "https://www.linkedin.com/in/alice-smith", "bio": "Cloud Architect at TechCorp"},
    {"id": 2, "first_name": "Bob", "last_name": "Jones", "linkedin": "https://www.linkedin.com/in/bob-jones", "bio": "Senior DevOps Engineer"},
    {"id": 3, "first_name": "Charlie", "last_name": "Brown", "linkedin": "https://www.linkedin.com/in/charlie-brown", "bio": "Data Scientist"},
    {"id": 4, "first_name": "Diana", "last_name": "Prince", "linkedin": "https://www.linkedin.com/in/diana-prince", "bio": "Security Expert"},
    {"id": 5, "first_name": "Evan", "last_name": "Wright", "linkedin": "https://www.linkedin.com/in/evan-wright", "bio": "Frontend Wizard"},
    {"id": 6, "first_name": "Fiona", "last_name": "Gallagher", "linkedin": "https://www.linkedin.com/in/fiona-gallagher", "bio": "Product Manager"},
    {"id": 7, "first_name": "George", "last_name": "Miller", "linkedin": "https://www.linkedin.com/in/george-miller", "bio": "Kubernetes Master"},
    {"id": 8, "first_name": "Hannah", "last_name": "Lee", "linkedin": "https://www.linkedin.com/in/hannah-lee", "bio": "AI Researcher"},
]

TALKS = [
    {
        "id": 101,
        "title": "Keynote: The Future of Cloud Computing",
        "speaker_ids": [1],
        "categories": ["Keynote", "Cloud Strategy"],
        "description": "An overview of where Google Cloud is heading in the next 5 years.",
        "time": "09:00 AM",
        "duration_minutes": 45
    },
    {
        "id": 102,
        "title": "Serverless Architectures with Cloud Run",
        "speaker_ids": [2, 5],
        "categories": ["Serverless", "DevOps"],
        "description": "How to build scalable applications without managing servers.",
        "time": "10:00 AM",
        "duration_minutes": 45
    },
    {
        "id": 103,
        "title": "BigQuery for Big Data Analytics",
        "speaker_ids": [3],
        "categories": ["Data", "Analytics"],
        "description": "Deep dive into data warehousing and analytics with BigQuery.",
        "time": "11:00 AM",
        "duration_minutes": 45
    },
    {
        "id": 104,
        "title": "Zero Trust Security Model",
        "speaker_ids": [4],
        "categories": ["Security", "Networking"],
        "description": "Implementing Zero Trust principles in your Google Cloud environment.",
        "time": "12:00 PM",
        "duration_minutes": 45
    },
    {
        "id": 999,
        "title": "Lunch Break",
        "speaker_ids": [],
        "categories": ["Networking"],
        "description": "Enjoy a healthy lunch and network with peers.",
        "time": "01:00 PM",
        "duration_minutes": 60,
        "is_break": True
    },
    {
        "id": 105,
        "title": "Kubernetes Best Practices",
        "speaker_ids": [7],
        "categories": ["Containers", "Kubernetes"],
        "description": "Tips and tricks for managing GKE clusters effectively.",
        "time": "02:00 PM",
        "duration_minutes": 45
    },
    {
        "id": 106,
        "title": "AI/ML on Google Cloud",
        "speaker_ids": [8, 3],
        "categories": ["AI", "Machine Learning"],
        "description": "Building and deploying ML models with Vertex AI.",
        "time": "03:00 PM",
        "duration_minutes": 45
    },
    {
        "id": 107,
        "title": "Modern App Development",
        "speaker_ids": [5, 6],
        "categories": ["App Dev", "Productivity"],
        "description": "Tools and techniques for modern application development.",
        "time": "04:00 PM",
        "duration_minutes": 45
    },
    {
        "id": 109,
        "title": "Scaling with Anthos",
        "speaker_ids": [2],
        "categories": ["Hybrid Cloud", "Anthos"],
        "description": "Managing apps across on-premises and cloud environments.",
        "time": "05:00 PM",
        "duration_minutes": 45
    },
    {
        "id": 110,
        "title": "Database Scalability with Spanner",
        "speaker_ids": [4, 7],
        "categories": ["Database", "Scalability"],
        "description": "Global consistency and high availability with Cloud Spanner.",
        "time": "06:00 PM",
        "duration_minutes": 45
    },
    {
        "id": 108,
        "title": "Closing Remarks",
        "speaker_ids": [1],
        "categories": ["Keynote"],
        "description": "Wrapping up the day and looking forward.",
        "time": "07:00 PM",
        "duration_minutes": 30
    }
]

def get_speaker_by_id(speaker_id):
    return next((s for s in SPEAKERS if s["id"] == speaker_id), None)

def enrich_talks(talks):
    enriched = []
    for talk in talks:
        talk_speakers = [get_speaker_by_id(sid) for sid in talk.get("speaker_ids", [])]
        new_talk = talk.copy()
        new_talk["speakers"] = talk_speakers
        enriched.append(new_talk)
    return enriched

@app.route('/')
def index():
    current_date = datetime.now().strftime("%A, %B %d, %Y")
    enriched_talks = enrich_talks(TALKS)
    return render_template('index.html', 
                           current_date=current_date, 
                           talks=enriched_talks,
                           location="Google Cloud Campus, Sunnyvale, CA")

if __name__ == '__main__':
    app.run(debug=True, port=8080)

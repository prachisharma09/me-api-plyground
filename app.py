from fastapi import FastAPI

# App initialize
app = FastAPI(title="Me-API Playground")

# Root endpoint
@app.get("/")
def home():
    return {"message": "Welcome to Me-API Playground"}

# Health endpoint
@app.get("/health")
def health_check():
    return {"status": "ok"}

# Dummy profile endpoint (sample data)
@app.get("/profile")
def get_profile():
    return {
        "name": "Prachi Sharma",
        "email": "prachi.sharma9807@gmail.com",
        "education": ["M.Sc. IT"],
        "skills": ["Python", "SQL", "FastAPI"],
        "projects": [
            {
                "title": "Electricity Demand Forecasting",
                "description": "Predict electricity demand using ML",
                "links": ["https://github.com/yourusername/project"]
            }
        ],
        "work": ["Internship at global IT Provider"],
        "links": {
            "github": "https://github.com/yourusername",
            "linkedin": "https://linkedin.com/in/yourprofile",
            "portfolio": "https://yourportfolio.com"
        }
    }

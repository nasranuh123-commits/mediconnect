
from flask import Flask, render_template, request

app = app = Flask(
    __name__,
    template_folder="app/templates",
    static_folder="app/static"
)

# --------------------------------------------------
# DEMONSTRATION DOCTOR DATA
# These are fictional profiles for development.
# --------------------------------------------------

doctors = [
    {
        "id": 1,
        "name": "Dr. Amina Hassan",
        "specialty": "Endocrinologist",
        "location": "Nairobi",
        "county": "Nairobi",
        "experience": "12 years",
        "fee": "KES 3,000",
        "initials": "AH",
        "description": "Specialist in thyroid conditions and hormonal health."
    },
    {
        "id": 2,
        "name": "Dr. Daniel Mwangi",
        "specialty": "Cardiologist",
        "location": "Nairobi",
        "county": "Nairobi",
        "experience": "15 years",
        "fee": "KES 3,500",
        "initials": "DM",
        "description": "Specialist in heart health and cardiovascular care."
    },
    {
        "id": 3,
        "name": "Dr. Sarah Wanjiku",
        "specialty": "Gynecologist",
        "location": "Mombasa",
        "county": "Mombasa",
        "experience": "10 years",
        "fee": "KES 2,500",
        "initials": "SW",
        "description": "Specialist in women's reproductive healthcare."
    },
    {
        "id": 4,
        "name": "Dr. James Otieno",
        "specialty": "Neurologist",
        "location": "Kisumu",
        "county": "Kisumu",
        "experience": "11 years",
        "fee": "KES 3,000",
        "initials": "JO",
        "description": "Specialist in neurological and nervous-system conditions."
    },
    {
        "id": 5,
        "name": "Dr. Fatima Noor",
        "specialty": "Pediatrician",
        "location": "Nairobi",
        "county": "Nairobi",
        "experience": "9 years",
        "fee": "KES 2,500",
        "initials": "FN",
        "description": "Focused on children's health and development."
    },
    {
        "id": 6,
        "name": "Dr. Peter Kamau",
        "specialty": "Urologist",
        "location": "Nakuru",
        "county": "Nakuru",
        "experience": "13 years",
        "fee": "KES 3,000",
        "initials": "PK",
        "description": "Specialist in urinary and male reproductive health."
    },
    {
        "id": 7,
        "name": "Dr. Grace Njeri",
        "specialty": "Dermatologist",
        "location": "Eldoret",
        "county": "Uasin Gishu",
        "experience": "8 years",
        "fee": "KES 2,500",
        "initials": "GN",
        "description": "Specialist in skin and dermatological conditions."
    },
    {
        "id": 8,
        "name": "Dr. Hassan Ali",
        "specialty": "Nephrologist",
        "location": "Mombasa",
        "county": "Mombasa",
        "experience": "14 years",
        "fee": "KES 3,500",
        "initials": "HA",
        "description": "Specialist in kidney health and kidney-related conditions."
    },
    {
        "id": 9,
        "name": "Dr. Mary Achieng",
        "specialty": "Ophthalmologist",
        "location": "Kisumu",
        "county": "Kisumu",
        "experience": "7 years",
        "fee": "KES 2,500",
        "initials": "MA",
        "description": "Specialist in eye health and vision care."
    },
    {
        "id": 10,
        "name": "Dr. David Kiptoo",
        "specialty": "Orthopedic Surgeon",
        "location": "Eldoret",
        "county": "Uasin Gishu",
        "experience": "16 years",
        "fee": "KES 4,000",
        "initials": "DK",
        "description": "Specialist in bones, joints and musculoskeletal care."
    }
]

# --------------------------------------------------
# MEDICAL SPECIALTY CATEGORIES
# --------------------------------------------------

specialties = [
    "Endocrinologist",
    "Cardiologist",
    "Neurologist",
    "Neurosurgeon",
    "Gynecologist",
    "Obstetrician",
    "Urologist",
    "Nephrologist",
    "Gastroenterologist",
    "Dermatologist",
    "Ophthalmologist",
    "ENT Specialist",
    "Orthopedic Surgeon",
    "Psychiatrist",
    "Pulmonologist",
    "Oncologist",
    "Rheumatologist",
    "Pediatrician",
    "General Surgeon",
    "Hematologist",
    "Dentist",
    "Physiotherapist"
]

# --------------------------------------------------
# HOMEPAGE AND DOCTOR SEARCH
# --------------------------------------------------

@app.route("/")
def home():

    search = request.args.get("search", "").strip()
    specialty = request.args.get("specialty", "").strip()
    location = request.args.get("location", "").strip()

    filtered_doctors = doctors

    if search:
        filtered_doctors = [
            doctor for doctor in filtered_doctors
            if search.lower() in doctor["name"].lower()
            or search.lower() in doctor["specialty"].lower()
            or search.lower() in doctor["location"].lower()
        ]

    if specialty:
        filtered_doctors = [
            doctor for doctor in filtered_doctors
            if doctor["specialty"].lower() == specialty.lower()
        ]

    if location:
        filtered_doctors = [
            doctor for doctor in filtered_doctors
            if location.lower() in doctor["location"].lower()
            or location.lower() in doctor["county"].lower()
        ]

    return render_template(
        "index.html",
        doctors=filtered_doctors,
        specialties=specialties,
        search=search,
        selected_specialty=specialty,
        selected_location=location,
        total_doctors=len(doctors)
    )


if __name__ == "__main__":
    app.run(debug=True)

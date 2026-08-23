UNIVERSITY_ROUTING_MAP = {
    "Water Management": "IIT (ISM) Dhanbad - Water Research Center",
    "Agriculture": "Birsa Agricultural University, Ranchi",
    "Healthcare": "Central University of Jharkhand (CUJ) - Health Tech Hub",
    "Education": "Ranchi University - Digital Innovation Lab",
    "Sanitation": "NIT Jamshedpur - Environmental Engineering Department",
    "Infrastructure & Energy": "BIT Mesra - Civil & Renewable Energy Center",
    "Environment & Forests": "Central University of Jharkhand (CUJ) - Environmental Sciences"
}

DISTRICT_COORDINATES = {
    "Ranchi": (23.3441, 85.3096),
    "Dhanbad": (23.7957, 86.4304),
    "Bokaro": (23.6693, 86.1511),
    "Jamshedpur": (22.8046, 86.2029),
    "Hazaribagh": (23.9925, 85.3637),
    "Dumka": (24.2676, 87.2489),
    "Deoghar": (24.4826, 86.6967),
    "Giridih": (24.1913, 86.3013),
    "Palamu": (24.0384, 84.0722),
    "Chaibasa": (22.5532, 85.8086),
    "Ramgarh": (23.6300, 85.5100),
    "Koderma": (24.4670, 85.5940)
}

def route_problem_to_university(category: str, district: str = "Ranchi") -> str:
    """
    Automated routing logic matching category domains to primary nodal universities in Jharkhand.
    """
    assigned_hei = UNIVERSITY_ROUTING_MAP.get(category)
    if not assigned_hei:
        assigned_hei = "Central University of Jharkhand (CUJ) - Multi-disciplinary Wing"
    return assigned_hei

def calculate_urgency(title: str, description: str) -> int:
    """
    Algorithmic 1-10 Urgency Scoring Engine.
    Evaluates keyword risk density, severe health hazard indicators, and community impact text.
    """
    text = f"{title} {description}".lower()
    score = 4.0
    
    # Critical high-severity risk indicators (+3.0)
    high_keywords = [
        "arsenic", "poison", "outbreak", "death", "fatal", "cholera", "toxic", 
        "emergency", "collapsed", "acute", "casualty", "epidemic", "hazard"
    ]
    
    # Moderate severity risk indicators (+1.5)
    medium_keywords = [
        "contamination", "flood", "malaria", "dengue", "drought", "maternal", 
        "pregnant", "broken", "tube-well", "turbidity", "failure", "pollution", 
        "disrupted", "shortage", "anemia"
    ]

    # Mild severity indicators (+0.5)
    mild_keywords = [
        "pothole", "lighting", "cleanliness", "trash", "book", "classroom", "wire"
    ]

    for kw in high_keywords:
        if kw in text:
            score += 2.5

    for kw in medium_keywords:
        if kw in text:
            score += 1.25

    for kw in mild_keywords:
        if kw in text:
            score += 0.5

    final_score = int(round(min(10.0, max(1.0, score))))
    return final_score

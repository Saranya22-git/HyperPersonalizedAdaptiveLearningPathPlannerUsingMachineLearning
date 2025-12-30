# src/role_skill_mapping.py

ROLE_SKILL_MAP = {
    "Data Analyst": {
        "skills": ["Python", "SQL", "Statistics", "Data Analytics"],
        "description": "Focuses on analyzing and interpreting data for business insights."
    },
    "Data Scientist": {
        "skills": ["Python", "Statistics", "Machine Learning", "Data Analytics"],
        "description": "Builds predictive models and extracts insights from data."
    },
    "Machine Learning Engineer": {
        "skills": ["Python", "Machine Learning", "Deep Learning"],
        "description": "Designs and deploys scalable machine learning systems."
    },
    "AI Engineer": {
        "skills": ["Python", "Machine Learning", "Deep Learning", "NLP"],
        "description": "Develops AI-driven applications and intelligent systems."
    },
    "Business Analyst": {
        "skills": ["Excel", "SQL", "Statistics", "Data Analytics"],
        "description": "Bridges business requirements with data-driven solutions."
    },
    "Backend Developer": {
        "skills": ["Python", "Backend", "System Design"],
        "description": "Builds scalable backend systems and APIs."
    }
}


def get_role_skills(role):
    """
    Returns required skills for a given career role
    """
    return ROLE_SKILL_MAP.get(role, {}).get("skills", [])

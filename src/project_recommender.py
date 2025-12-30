# src/project_recommender.py

PROJECTS_BY_LEVEL = {
    "Low": {
        "Beginner": "Fundamental Practice Project"
    },
    "Medium": {
        "Intermediate": "Real-World Case Study Project"
    },
    "High": {
        "Advanced": "End-to-End Industry Level Project"
    }
}


def recommend_project(mastery_level):
    """
    Recommends project based on mastery level
    """
    if mastery_level == "Low":
        return PROJECTS_BY_LEVEL["Low"]["Beginner"]
    elif mastery_level == "Medium":
        return PROJECTS_BY_LEVEL["Medium"]["Intermediate"]
    else:
        return PROJECTS_BY_LEVEL["High"]["Advanced"]

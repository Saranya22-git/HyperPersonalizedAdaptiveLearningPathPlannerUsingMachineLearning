# src/interview_questions.py

INTERVIEW_QUESTIONS = {
    "Data Analyst": {
        "Low": [
            "What is data analysis?",
            "What is the difference between structured and unstructured data?",
            "What is a primary key in SQL?"
        ],
        "Medium": [
            "What is the difference between INNER JOIN and LEFT JOIN?",
            "How do you handle missing values in a dataset?",
            "Explain normalization in databases."
        ],
        "High": [
            "Explain window functions with an example.",
            "How would you optimize a slow SQL query?",
            "Describe a real-world data analysis project you worked on."
        ]
    },

    "Data Scientist": {
        "Low": [
            "What is data science?",
            "What is supervised learning?",
            "What is overfitting?"
        ],
        "Medium": [
            "Explain bias–variance tradeoff.",
            "Difference between classification and regression?",
            "What is feature scaling?"
        ],
        "High": [
            "How do you evaluate a machine learning model?",
            "Explain cross-validation.",
            "Describe an end-to-end data science project."
        ]
    },

    "Machine Learning Engineer": {
        "Low": [
            "What is machine learning?",
            "Difference between training and testing data?",
            "What is a feature?"
        ],
        "Medium": [
            "Explain Random Forest algorithm.",
            "What is hyperparameter tuning?",
            "Difference between bagging and boosting?"
        ],
        "High": [
            "How do you deploy an ML model?",
            "Explain model drift.",
            "Design an ML pipeline for a real-world problem."
        ]
    },

    "AI Engineer": {
        "Low": [
            "What is Artificial Intelligence?",
            "What is the difference between AI and ML?",
            "What is a neural network?"
        ],
        "Medium": [
            "Explain CNN architecture.",
            "What is NLP?",
            "Difference between rule-based AI and learning-based AI?"
        ],
        "High": [
            "Explain transformers architecture.",
            "How do you build an AI-powered system?",
            "Discuss ethical challenges in AI."
        ]
    },

    "Business Analyst": {
        "Low": [
            "What is business analysis?",
            "What are business requirements?",
            "Difference between functional and non-functional requirements?"
        ],
        "Medium": [
            "What is SWOT analysis?",
            "How do you gather business requirements?",
            "Explain use case diagrams."
        ],
        "High": [
            "How do you translate business problems into data solutions?",
            "Describe a business case you worked on.",
            "How do you measure business success?"
        ]
    },

    "Backend Developer": {
        "Low": [
            "What is backend development?",
            "What is an API?",
            "Difference between GET and POST?"
        ],
        "Medium": [
            "What is REST architecture?",
            "How does authentication work?",
            "Explain database indexing."
        ],
        "High": [
            "Design a scalable backend system.",
            "How do you handle concurrency?",
            "Explain system design trade-offs."
        ]
    }
}


def get_interview_questions(role, mastery_level):
    """
    Returns interview questions based on role and mastery level
    """
    return INTERVIEW_QUESTIONS.get(role, {}).get(mastery_level, [])

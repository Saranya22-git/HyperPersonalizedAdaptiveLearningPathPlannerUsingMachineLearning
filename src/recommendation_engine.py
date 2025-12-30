# src/recommendation_engine.py

def recommend_next_topic(df, main_topic, sub_topic, mastery_level):
    """
    Recommend next learning topic based on mastery level
    """

    topic_df = df[df["main_topic"] == main_topic]

    difficulty_order = ["Beginner", "Intermediate", "Advanced"]

    current_difficulty = topic_df[
        topic_df["sub_topic"] == sub_topic
    ]["difficulty"].values[0]

    current_index = difficulty_order.index(current_difficulty)

    if mastery_level == "Low":
        recommended_topic = sub_topic
        explanation = "Revisiting this topic will help strengthen your fundamentals."

    elif mastery_level == "Medium":
        same_level_topics = topic_df[
            topic_df["difficulty"] == current_difficulty
        ]["sub_topic"].tolist()

        try:
            idx = same_level_topics.index(sub_topic)
            recommended_topic = same_level_topics[idx + 1]
        except:
            recommended_topic = sub_topic

        explanation = "You are ready to progress within the same difficulty level."

    else:  # High mastery
        if current_index < len(difficulty_order) - 1:
            next_difficulty = difficulty_order[current_index + 1]
            recommended_topic = topic_df[
                topic_df["difficulty"] == next_difficulty
            ]["sub_topic"].iloc[0]
        else:
            recommended_topic = sub_topic

        explanation = "You have strong mastery and can move to advanced topics."

    return recommended_topic, explanation

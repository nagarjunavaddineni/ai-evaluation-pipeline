def calculate_accuracy(expected_answer, actual_answer):

    expected = expected_answer.lower().strip()

    actual = actual_answer.lower().strip()

    if expected in actual:
        return 1

    return 0


def calculate_relevancy(question, actual_answer):

    question_words = set(
        question.lower().split()
    )

    answer_words = set(
        actual_answer.lower().split()
    )

    common_words = question_words.intersection(
        answer_words
    )

    if len(question_words) == 0:
        return 0

    score = len(common_words) / len(question_words)

    return round(score, 2)


def calculate_hallucination(expected_answer, actual_answer):

    expected = expected_answer.lower().strip()

    actual = actual_answer.lower().strip()

    if expected in actual:
        return 0

    return 1
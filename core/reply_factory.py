
from .constants import BOT_WELCOME_MESSAGE, PYTHON_QUESTION_LIST


def generate_bot_responses(message, session):
    bot_responses = []

    current_question_id = session.get("current_question_id")
    if current_question_id is None:
        bot_responses.append(BOT_WELCOME_MESSAGE)

    success, error = record_current_answer(message, current_question_id, session)

    if not success:
        return [error]

    next_question, next_question_id = get_next_question(current_question_id)

    if next_question:
        bot_responses.append(next_question)
    else:
        final_response = generate_final_response(session)
        bot_responses.append(final_response)

    session["current_question_id"] = next_question_id
    session.save()

    return bot_responses


def record_current_answer(answer, current_question_id, session):
    if current_question_id == -1:
        return False, "Test Completed"
    if current_question_id is None:
        return True, ""
    print(current_question_id)
    questions = PYTHON_QUESTION_LIST

    if current_question_id<0 or current_question_id> len(questions):
        return False, "Invalid Question Number"
    
    allOptions = questions[current_question_id]
    if answer not in allOptions["options"]:
        return False, "Option is Invalid"
        
    
    user_answers = session.get("user_answers", {})
    user_answers[current_question_id] = answer.strip().lower()
    session["user_answers"] = user_answers
    '''
    Validates and stores the answer for the current question to django session.
    '''
    return True, ""


def get_next_question(current_question_id):
    next_id = 0 if current_question_id is None else current_question_id + 1

    if next_id < len(PYTHON_QUESTION_LIST):
        q = PYTHON_QUESTION_LIST[next_id]
        options_text = "\n".join([f"{i+1}. {opt}" for i, opt in enumerate(q["options"])])
        question_text = f"{q['question_text']}\n\nOptions:\n{options_text}"
        return question_text, next_id

    return None, -1


def generate_final_response(session):
    user_answers = session.get("user_answers", {})
    score = 0

    for idx, q in enumerate(PYTHON_QUESTION_LIST):
        correct_answer = q["answer"].strip().lower()
        user_answer = user_answers.get(idx, "").strip().lower()
        if user_answer == correct_answer:
            score += 1

    total = len(PYTHON_QUESTION_LIST)
    return f"🎉 Quiz completed! You scored {score} out of {total}."
    '''
    Creates a final result message including a score based on the answers
    by the user for questions in the PYTHON_QUESTION_LIST.
    '''

    return "dummy result"

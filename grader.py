def grade(action, correct_label):
    if action == correct_label:
        return 1.0
    elif action in correct_label or correct_label in action:
        return 0.5
    return 0.0
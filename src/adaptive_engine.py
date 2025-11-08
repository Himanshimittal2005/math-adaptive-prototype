# src/adaptive_engine.py
def next_difficulty(current, history):
    """
    Decide next difficulty based on last 2 answers.
    """
    if len(history) < 2:
        return current
    
    last_two = history[-2:]
    correct_count = sum(1 for h in last_two if h["correct"])
    
    if correct_count == 2:  # Doing well
        return "Medium" if current=="Easy" else "Hard" if current=="Medium" else "Hard"
    elif correct_count == 0:  # Struggling
        return "Medium" if current=="Hard" else "Easy" if current=="Medium" else "Easy"
    else:
        return current

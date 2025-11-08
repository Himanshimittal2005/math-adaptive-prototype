# src/tracker.py
class Tracker:
    """
    Tracks user performance: correctness and response time.
    """
    def __init__(self):
        self.history = []

    def log(self, problem, correct_answer, user_answer, time_taken):
        self.history.append({
            "problem": problem,
            "correct_answer": correct_answer,
            "user_answer": user_answer,
            "correct": user_answer == correct_answer,
            "time": time_taken
        })

    def summary(self):
        total = len(self.history)
        correct = sum(1 for h in self.history if h["correct"])
        avg_time = sum(h["time"] for h in self.history)/total if total > 0 else 0
        return {
            "total": total,
            "correct": correct,
            "accuracy": round(correct/total*100, 2) if total > 0 else 0,
            "avg_time": round(avg_time, 2)
        }

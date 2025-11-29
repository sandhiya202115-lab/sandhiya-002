from datetime import date

def detect_cycle(task_dict):
    visited = set()
    stack = set()

    def dfs(task_id):
        if task_id not in task_dict:
            return False
        if task_id in stack:
            return True
        if task_id in visited:
            return False

        visited.add(task_id)
        stack.add(task_id)

        for dep in task_dict[task_id].get("dependencies", []):
            if dfs(dep):
                return True

        stack.remove(task_id)
        return False

    return any(dfs(task) for task in task_dict)
    

def calculate_score(task, all_tasks):
    today = date.today()

    # urgency
    days_left = (task["due_date"] - today).days
    urgency = 10 if days_left < 0 else max(0, 10 - days_left)

    # importance
    importance = task["importance"]

    # effort (smaller effort = higher score)
    effort_score = max(1, 10 - task["estimated_hours"])

    # dependency weight
    reverse_deps = sum(task["title"] in t.get("dependencies", []) for t in all_tasks)
    dependency_score = reverse_deps * 2

    total_score = urgency * 0.4 + importance * 0.4 + effort_score * 0.1 + dependency_score * 0.1

    explanation = (
        f"Urgency={urgency}, Importance={importance}, "
        f"EffortScore={effort_score}, Blocks={reverse_deps}"
    )

    return round(total_score, 3), explanation

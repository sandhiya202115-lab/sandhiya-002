from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import TaskSerializer
from .scoring import calculate_score, detect_cycle

@api_view(['POST'])
def analyze_tasks(request):
    tasks = request.data

    # cycle detection
    task_dict = {t["title"]: t for t in tasks}
    if detect_cycle(task_dict):
        return Response({"error": "Circular dependency detected"}, status=400)

    results = []
    for t in tasks:
        score, explanation = calculate_score(t, tasks)
        t["score"] = score
        t["explanation"] = explanation
        results.append(t)

    results.sort(key=lambda x: x["score"], reverse=True)
    return Response(results)


@api_view(['GET'])
def suggest_tasks(request):
    tasks = request.data.get("tasks", [])
    tasks_with_scores = []

    for t in tasks:
        score, exp = calculate_score(t, tasks)
        t["score"] = score
        t["explanation"] = exp
        tasks_with_scores.append(t)

    tasks_with_scores.sort(key=lambda x: x["score"], reverse=True)

    return Response({"top_3": tasks_with_scores[:3]})

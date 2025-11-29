import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .scoring import calculate_task_score

@csrf_exempt

def analyze(request):
    if request.method=="POST":
        data=json.loads(request.body)
        tasks=data.get("tasks",[])

        results=[]

        for t in tasks:
            t["score"]=calculate_task_score(t)
            results.append(t)

        results.sort(key=lambda x: x["score"],reverse=True)

        return JsonResponse({"tasks":results})
    

@csrf_exempt 

def suggest(request):
    sample=[
        {
            "title":"Study Django","due_date":"2025-11-29","importance":8,"estimated_hours":3
        },
        {
            "title":"Finish Resume","due_date":"2025-11-30","importance":9,"estimated_hours":1
        },
        {
            "title":"Clean Desk","due_date":"2025-13-05","importance":3,"estimated_hours":1
        }
    ]
    for t in sample:
        t["score"]=calculate_task_score(t)

    sample.sort(key=lambda x :x["score"],reverse=True)

    return JsonResponse({
        "top_tasks":sample[:3],
        "message":"Top priorities chosen based on urgency, importance and effort."
    })


from datetime import date,datetime

def calculate_task_score(task):
    score=0
    today=date.today()
    try:
        due=datetime.strftime(task["due_date"],"%Y-%m-%d").date()
    except:
        return 0
    
    days_left =(due-today).days

    if days_left <0:
        score+=100
    elif days_left<=3:
        score+=50
    elif days_left<=7:
        score+=25

    imp=task.get("importance",5)
    score+=imp *5

    hours=task.get("estimated_hours",1)

    if hours<2:
        score+=10
    if task.get("dapenencies"):
        score-=20
    
    return score
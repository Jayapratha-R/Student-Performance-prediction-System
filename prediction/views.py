from django.shortcuts import render

def register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        attendance = float(request.POST.get('attendance', 0))
        study_hours = float(request.POST.get('hours', 0))
        previous_score = float(request.POST.get('score', 0))
        internal = float(request.POST.get('internal', 0))
        assignment = float(request.POST.get('assignment', 0))

        # Prediction Logic
        prediction = (attendance * 0.2) + (study_hours * 3.0) + (previous_score * 0.2) + (internal * 1.0) + (assignment * 1.0)
        
        if prediction > 100:
            prediction = 100

        # Pass/Fail Status Logic (40-ku mela irundha Pass)
        if prediction >= 40:
            status = "Pass"
            status_color = "success" # Green color
        else:
            status = "Fail"
            status_color = "danger" # Red color

        return render(request, 'result.html', {
            'name': name, 
            'prediction': round(prediction, 1),
            'status': status,
            'color': status_color
        })

    return render(request, 'register.html')
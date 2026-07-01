from django.shortcuts import render, redirect
from .forms import TotalBudgetForm, ActivityForm, loginform

def budget_view(request):
    # Initialize the session storage if it doesn't exist yet
    if 'actbuddead' not in request.session:
        request.session['actbuddead'] = {}
    if 'total_budget' not in request.session:
        request.session['total_budget'] = 0

    # Handle Reset Button
    if 'reset' in request.POST:
        request.session.flush()
        return redirect('/budget/home_page/')

    budget_form = TotalBudgetForm(request.POST or None)
    activity_form = ActivityForm(request.POST or None)

    # 1. Handle setting the total budget
    if 'set_budget' in request.POST and budget_form.is_valid():
        request.session['total_budget'] = budget_form.cleaned_data['total_budget']
        request.session.modified = True
        return redirect('/budget/home_page/')

    # 2. Handle adding an individual activity
    if 'add_activity' in request.POST and activity_form.is_valid():
        activity = activity_form.cleaned_data['activity']
        budact = activity_form.cleaned_data['budact']
        deadline = activity_form.cleaned_data['deadline']

        # Update the dictionary stored in the session
        # Django session data requires string keys, matching your script's behavior
        current_dict = request.session['actbuddead']
        current_dict[activity] = [budact, deadline]  # Stored as a list in JSON
        request.session['actbuddead'] = current_dict
        request.session.modified = True
        return redirect('/budget/home_page/')
    # --- Summary Calculations (Replaces your terminal print statements) ---
    total_budget = request.session['total_budget']
    actbuddead = request.session['actbuddead']
    
    # Calculate current sum from the session dictionary
    current_sum = sum(item[0] for item in actbuddead.values())
    
    # Calculate warnings/remaining budget
    is_exceeded = current_sum > total_budget
    difference = abs(total_budget - current_sum)

    context = {
        'budget_form': budget_form,
        'activity_form': activity_form,
        'total_budget': total_budget,
        'actbuddead': actbuddead,
        'current_sum': current_sum,
        'is_exceeded': is_exceeded,
        'difference': difference,
    }

    return render(request, 'homepage.html', context)
def index(request):
    if request.method == 'POST':
        login_form = loginform(request.POST)
        if login_form.is_valid():
            # Save user info in session (optional)
            request.session['user_name'] = login_form.cleaned_data.get('name')
            request.session['user_email'] = login_form.cleaned_data.get('email')
            request.session['user_age'] = login_form.cleaned_data.get('age')
            return redirect('home_page')
    else:
        login_form = loginform()

    context = {"log_form": login_form}
    return render(request, "login.html", context)
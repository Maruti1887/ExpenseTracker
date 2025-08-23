from django.shortcuts import render, redirect
from .models import CurrentBalance, TrackingHistory
from django.db.models import Sum
from django.contrib import messages


# Create your views here.
def index(request):
    if request.method == 'POST':
        description = request.POST.get('description')
        amount = request.POST.get('amount')

        if not description or amount == '' or float(amount) == 0:
            messages.error(request, 'Description cannot be empty and amount cannot be zero.')
            return redirect('/')  


        current_balance,_ = CurrentBalance.objects.get_or_create(id=1)
        expense_type = 'CREDIT'
        if float(amount) < 0 : 
            expense_type='DEBIT'
        
        trackingHistory= TrackingHistory.objects.create(amount = amount,
            expense_type=expense_type,
            current_balance=current_balance,
            description=description)
        
        current_balance.current_balance += float(amount)
        current_balance.save()
        return redirect('/')  # Redirect to the same page after processing the form
    
    current_balance,_ = CurrentBalance.objects.get_or_create(id=1)

    income = 0
    expense = 0
    for trackiing_history in TrackingHistory.objects.all():
        if trackiing_history.expense_type == 'CREDIT':
            income += float(trackiing_history.amount)
        else:
            expense += float(trackiing_history.amount)

    context = {'income': income,'expense': expense,'transactions': TrackingHistory.objects.all(),'current_balance': current_balance} 
    return render(request, 'index.html',context)
 
def delete_transaction(request, id):
    tracking_history = TrackingHistory.objects.filter(id=id)
    if tracking_history.exists():
        tracking_history = tracking_history[0]

        current_balanace, _ = CurrentBalance.objects.get_or_create(id=1)

        print("########")
        print(current_balanace.current_balance, tracking_history.amount)

        current_balanace.current_balance = current_balanace.current_balance - tracking_history.amount

        print("########")
        print(current_balanace.current_balance, tracking_history.amount)
        print('######')

        current_balanace.save()
        tracking_history.delete()

    return redirect('/')

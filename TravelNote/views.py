from django.core.exceptions import PermissionDenied
from django.shortcuts import render, redirect, get_object_or_404
from .models import Travel
from .forms import TravelCreateForm
from django.contrib.auth.decorators import login_required



def travel_list(request):
    travels = Travel.objects.all().order_by('-created_at')
    return render(request, 'TravelNote/travel_list.html', {'travels': travels})


@login_required
def travel_create(request):
    if request.method == 'POST':
        form = TravelCreateForm(request.POST, request.FILES)
        if form.is_valid():
            travel = form.save(commit=False)
            travel.author = request.user
            travel.save()
            return redirect('travel_list')
    else:
        form = TravelCreateForm()
    return render(request, 'TravelNote/travel_create.html', {'form': form})


@login_required
def travel_details(request, travel_id):
    travel = get_object_or_404(Travel, pk=travel_id)
    return render(request, 'TravelNote/travel_details.html', {'travel': travel})


@login_required
def travel_edit(request, travel_id):
    travel = get_object_or_404(Travel, pk=travel_id, author=request.user)
    if request.method == 'POST':
        form = TravelCreateForm(request.POST, request.FILES, instance=travel)
        if form.is_valid():
            form.save()
            return redirect('travel_details', travel_id=travel.id)
    else:
        form = TravelCreateForm(instance=travel)
    return render(request, 'TravelNote/travel_edit.html', {'travel': travel, 'form': form})

@login_required
def travel_delete(request, travel_id):
    travel = get_object_or_404(Travel, pk=travel_id)
    if request.user != travel.author:
        raise PermissionDenied

    if request.method == 'POST':
        travel.delete()
        return redirect('travel_list')
    # if request.method == 'POST':
    #     if request.user == travel.author:
    #         if 'confirm_delete' in request.POST:
    #             travel.delete()
    #             return redirect('travel_list')
    #         else:
    #             return redirect('travel_details', travel_id=travel.id)
    #     else:
    #         raise PermissionDenied

    # travels = Travel.objects.all().order_by('-created_at')
    return render(request, 'TravelNote/travel_details.html', {'travel': travel, 'confirm_delete': True})


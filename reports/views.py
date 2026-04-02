import json
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Report


ADMIN_ROWS = [
    {'ref':'Pot.0027','type':'Pothole Report',    'status':'Open'},
    {'ref':'Pot.0027','type':'Pothole Report',    'status':'Open'},
    {'ref':'Pot.0027','type':'Pothole Report',    'status':'Open'},
    {'ref':'Pot.0027','type':'Pothole Report',    'status':'Closed'},
    {'ref':'Pot.0020','type':'Water Leak Report', 'status':'Open'},
    {'ref':'Mat.2020','type':'Water Leak Report', 'status':'Open'},
    {'ref':'Pot.0020','type':'Electricity Report','status':'Closed'},
    {'ref':'Pot.0020','type':'Pothole Report',    'status':'Open'},
    {'ref':'Poh.0020','type':'Pothole Report',    'status':'Closed'},
    {'ref':'Oct.2020','type':'Waste Report',      'status':'Closed'},
    {'ref':'Pon.1020','type':'Water Leak Report', 'status':'Open'},
    {'ref':'Pot.2020','type':'Pothole Report',    'status':'Open'},
    {'ref':'Pon.1020','type':'Electricity Report','status':'Open'},
    {'ref':'Pot.2021','type':'Pothole Report',    'status':'Open'},
    {'ref':'Oct.2021','type':'Waste Report',      'status':'Closed'},
    {'ref':'Oct.2021','type':'Pothole Report',    'status':'Open'},
    {'ref':'Oct.3021','type':'Water Leak Report', 'status':'Open'},
    {'ref':'Oct.9021','type':'Electricity Report','status':'Open'},
    {'ref':'Oct.2021','type':'Pothole Report',    'status':'Open'},
    {'ref':'Oct.2021','type':'Waste Report',      'status':'Closed'},
    {'ref':'Pop2020', 'type':'Pothole Report',    'status':'Open'},
    {'ref':'Pop2021', 'type':'Water Leak Report', 'status':'Open'},
    {'ref':'Pop2021', 'type':'Pothole Report',    'status':'Closed'},
    {'ref':'Pop2021', 'type':'Electricity Report','status':'Open'},
    {'ref':'Pop2021', 'type':'Waste Report',      'status':'Closed'},
    {'ref':'Oct.2021','type':'Pothole Report',    'status':'Open'},
]

class FakeReport:
    def __init__(self, ref, cat, status, date):
        self.reference  = ref
        self._cat       = cat
        self._status    = status
        self.status     = status.lower().replace(' ', '_')
        self.created_at = date
    def get_status_display(self):   return self._status
    def get_category_display(self): return self._cat

from datetime import datetime
SAMPLE_REPORTS = [
    FakeReport('12345', 'Pothole',     'In Progress', datetime(2024,3,20,13,12)),
    FakeReport('67890', 'Water Leak',  'Completed',   datetime(2024,3,20,13,17)),
    FakeReport('11223', 'Electricity', 'Pending',     datetime(2024,3,20,13,18)),
    FakeReport('44556', 'Waste',       'Completed',   datetime(2024,3,19,10,5)),
    FakeReport('78901', 'Pothole',     'Pending',     datetime(2024,3,18,15,44)),
]


def submit_report(request):
    if request.method == 'POST':
        category    = request.POST.get('category') or request.POST.get('category_confirm')
        description = request.POST.get('description', '')
        latitude    = request.POST.get('latitude',  -26.2041)
        longitude   = request.POST.get('longitude', 28.0473)
        photo       = request.FILES.get('photo')

        if not category:
            messages.error(request, 'Please select a category.')
            return redirect('submit_report')

        report = Report.objects.create(
            category=category,
            description=description,
            latitude=float(latitude),
            longitude=float(longitude),
            photo=photo,
            status='pending',
        )
        messages.success(request,
            f'Report submitted! Your reference number is #{report.reference}')
        return redirect('my_reports')

    return render(request, 'reports/submit.html')


def my_reports(request):
    real_reports = list(Report.objects.all())
    all_reports  = SAMPLE_REPORTS + real_reports
    return render(request, 'reports/my_reports.html', {
        'reports':    all_reports,
        'admin_rows': ADMIN_ROWS,
    })


def public_map(request):
    real_reports = Report.objects.all()
    markers = []
    for r in real_reports:
        markers.append({
            'ref':      r.reference,
            'category': r.get_category_display(),
            'status':   r.get_status_display(),
            'lat':      r.latitude,
            'lng':      r.longitude,
        })
    hardcoded = [
        {'ref':'12345','category':'Pothole',    'status':'In Progress','lat':-26.2041,'lng':28.0473},
        {'ref':'67890','category':'Water Leak', 'status':'Completed',  'lat':-26.1970,'lng':28.0330},
        {'ref':'11223','category':'Electricity','status':'Pending',    'lat':-26.2100,'lng':28.0550},
        {'ref':'44556','category':'Waste',      'status':'Completed',  'lat':-26.2200,'lng':28.0400},
        {'ref':'78901','category':'Pothole',    'status':'Open',       'lat':-26.1900,'lng':28.0600},
        {'ref':'33221','category':'Water Leak', 'status':'Closed',     'lat':-26.2150,'lng':28.0250},
        {'ref':'99001','category':'Pothole',    'status':'Open',       'lat':-26.2300,'lng':28.0500},
        {'ref':'55443','category':'Waste',      'status':'Closed',     'lat':-26.1850,'lng':28.0700},
    ]
    return render(request, 'reports/public_map.html', {
        'markers_json': json.dumps(hardcoded + markers),
    })
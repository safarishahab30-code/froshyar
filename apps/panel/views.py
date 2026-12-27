from django.shortcuts import render
from django.http import HttpResponse

def dashboard_view(request):
    return HttpResponse('<h1>پنل فروشنده فروشیار</h1><p>خوش مدید شهاب عزیز! پنل با موفقیت متصل شد.</p>')


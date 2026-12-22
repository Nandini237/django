from django.http import HttpResponse


def Captain(request):
    return HttpResponse("RCB Captain")

def ViceCaptain(request):
    return HttpResponse("RCB Vice Captain")
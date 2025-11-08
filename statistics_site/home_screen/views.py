from django.shortcuts import render, HttpResponse

# Create your views here.
def home(request):
    return render(request, "home.html")

# def query_database(request):
#     if request.method == "POST":
#         data = YourModel.objects.all()  # Example query
#         return render(request, 'your_template.html', {'data': data})
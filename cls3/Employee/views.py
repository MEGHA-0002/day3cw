from django.shortcuts import render
def employee(request):
  myobj = [
         {"name": "Asha", "title": "Software Engineer", "salary": 55000, "full_time": True},
        {"name": "Rahul", "title": "UI Designer", "salary": 42000, "full_time": False},
        {"name": "Meera", "title": "Project Manager", "salary": 68000, "full_time": True},
  ]
  return render(request,'index.html',{'myobj' :myobj})


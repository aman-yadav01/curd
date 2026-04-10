from django.shortcuts import render,redirect,get_object_or_404
from .models import ram

# Create your views here.
def home(request):
      if request.method == "POST":
        name=request.POST['name']
        fathername=request.POST['fathername']
        user=ram.objects.create(name=name,fathername=fathername)
        return redirect('home')  
       
      return render(request,"home.html")
def shyam(request):

       
       user=ram.objects.all()
       print(user)
       return render(request,"home.html",{'fm':user})  
def delete(request,id):
   user=ram.objects.get(pk=id)
   user.delete()
   return redirect("shyam")      
def edit(request, id):
    user = ram.objects.get(ram, pk=id)

    if request.method == "POST":
        name = request.POST.get('name')
        fathername = request.POST.get('fathername')

        if not name or not fathername:
            return render(request, "edit.html", {
                'data': user,
                'error': 'Fields empty nahi ho sakte'
            })

        user.name = name
        user.fathername = fathername
        user.save()
        return redirect('shyam')

    return render(request, "edit.html", {'data': user})



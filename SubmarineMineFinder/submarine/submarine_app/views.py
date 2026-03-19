from django.contrib import auth
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render,redirect
from.models import Submarineregister
# Create your views here.
def index(request):
    return render(request, 'index.html')

def home(request):
    return render(request, 'index.html')

def register(request):
    return render(request, 'register.html')



def registerhandler(request):
    message = None

    if request.method == "POST":
        name = request.POST.get('name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if not name or not username or not email or not password:
            message = "All fields are required!"
        elif Submarineregister.objects.filter(username=username).exists():
            message = "Username already taken!"
        elif Submarineregister.objects.filter(email=email).exists():
            message = "Email already registered!"
        else:
            user = Submarineregister.objects.create(name=name,username=username,email=email,password=password)
            user.save()
            return redirect('submarinelogin')

    return render(request, 'register.html', {'message': message})



def submarinelogin(request):
    message = None

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username or not password:
            message = "All fields are required!"
        else:
            try:
                user = Submarineregister.objects.get(username=username, password=password)
                request.session['user_id'] = user.id
                request.session['user_name'] = user.name
                return redirect('userhome')
            except Submarineregister.DoesNotExist:
                message = "Username or password is incorrect!"

    return render(request, 'login.html', {'message': message})


def userhome(request):
    return render(request, 'userhome.html')

def predictpage(request):
    return render(request, 'predict.html')

def predicthandler(request):
    import pickle
    import numpy as np
    from sklearn.linear_model import LogisticRegression

    path = "static/inputfiles"
    f = request.FILES["mineinput"]  # file
    fs = FileSystemStorage(location=path)  # file storage
    filename = fs.save(f.name, f)
    print("------------------------------------")
    print(f.name)
    with open(path + "/" + filename, 'r') as fr: #fileread
        fc = fr.read()  # file content

    print("fc=", fc)
    print("typefc=", type(fc))

    fcl = fc.split(',')
    print("fcl=", fcl)
    print("typefcl=", type(fcl))

    fct = tuple(fcl)
    print("fct=", fct)

    c = []
    for x in fct:
        c.append(float(x))
    print("c=", c)

    b = tuple(c)
    print("b=", b)
    print("typeb=", type(b))

    model=LogisticRegression()
    model = pickle.load(open("static/model/rockvsmine.pkl",'rb'))
    input_data_mine_numpy_array = np.asarray(b)
    input_data_mine_nparray_reshaped = input_data_mine_numpy_array.reshape(1, -1)
    p=model.predict(input_data_mine_nparray_reshaped)

    if (p[0]=='R'):
        result="Rock"
    else:
        result="Mine"


    return render(request, 'result.html', {'s':result})


def result(request):
    return render(request, 'result.html')

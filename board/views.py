from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'board/index.html') # index 함수는 요청을 받으면 board/index.html 템플릿을 렌더링하여 응답ss
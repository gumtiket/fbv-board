from django.shortcuts import render, redirect, reverse

# 강의자가 선호하는 흐름은 뷰 -> 템플릿 -> urls 순서
# Create your views here.
def index(request):
    return render(request, 'board/index.html') # index 함수는 요청을 받으면 board/index.html 템플릿을 렌더링하여 응답

from .models import Board

def list(request):
    board_list = Board.objects.all().order_by('-id') # 모든 게시물을 id 내림차순으로 조회 - 최신 글이 위로 오도록
    context = { #응답에 사용할 수 있도록 딕셔너리 형태로 컨텍스트 변수 생성
        'board_list': board_list,
    }
    return render(request, 'board/list.html', context) # list템플릿을 렌더링 할 때 context 변수를 함께 전달

def read(request, id):
    board = Board.objects.get(pk=id) # pk(primary key)로 게시물 조회
    board.incrementReadCount() # 조회수 1 증가
    return render(request, 'board/read.html', {'board': board}) # board 객체를 read 템플릿에 전달

def regist(request):
    if request.method == 'POST':
        # POST 요청 처리: 폼 데이터 저장
        title = request.POST['title']
        writer = request.POST.get('writer')
        content = request.POST['content']
        Board(title=title, writer=writer, content=content).save()
        return redirect(reverse('board:list'))  # 저장 후 목록 페이지로 리다이렉트
    else:
        # GET 요청 처리: 빈 폼 렌더링
        return render(request, 'board/regist.html')
    
def edit(request, id):
    board = Board.objects.get(pk=id)
    if request.method == 'POST':
        # POST 요청 처리: 폼 데이터로 게시물 수정
        board.title = request.POST['title'] # 값이 없다면 KeyError 발생
        board.writer = request.POST.get('writer', 'default') # 값이 없다면 default 반환, 설정하지 않았다면 None 반환
        board.content = request.POST['content']
        board.save()
        return redirect(reverse('board:read', args=[id,]))  # 수정 후 상세 페이지로 리다이렉트
    else:
        # GET 요청 처리: 기존 데이터로 폼 렌더링
        return render(request, 'board/edit.html', {'board': board})
    
def remove(request, id):
    board = Board.objects.get(pk=id)
    if request.method == 'POST':
        board.delete()
        return redirect(reverse('board:list')) # 삭제 후 목록 페이지로 리다이렉트
    else:
        return render(request, 'board/remove.html', {'board': board})
from django.db import models

# 모델 정의는 프로젝트 초기에, views와 템플릿은 이후에 작성하는 것이 일반적입니다. views와 템플릿의 순서는 유기적으로
from django.utils import timezone

class Board(models.Model):
    title = models.CharField(max_length=50)
    writer = models.CharField(max_length=30)
    content = models.TextField()
    regdate = models.DateTimeField(auto_now=timezone.now) # 등록날자
    readcount = models.IntegerField(default=0)

    def __str__(self):
        return '%s. %s(%d)' % (self.title, self.writer, self.readcount)
    def incrementReadCount(self): # 도메인 주도 설계(DDD)
        self.readcount += 1
        self.save()
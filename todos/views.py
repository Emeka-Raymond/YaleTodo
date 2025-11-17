from rest_framework import status,serializers

from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Todo
from .serializers import TodoSerializer
# Create your views here.

class TodoView(APIView):
    def post(self, request):
        try:
            serializers = TodoSerializer(data=request.data)
            if serializers.is_valid():
                serializers.save()
                return Response(serializers.data, status=status.HTTP_201_CREATED)
            return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        

def get(self, request):
        try:
            todos = Todo.objects.all()
            serializers = TodoSerializer(todos, many=True)
            return Response(serializers.data, status=status.HTTP_200_OK)
        except Exception as e:              
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        

class TodoDetailsView(APIView):
     # retrieve single todo - get
     def get(self,request,id):
          try:
               todo = Todo.objects.get(id=id)
               serializers = TodoSerializer
          except Exception as e:
               return Response({"Error":str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
          

     #uPDATE - pUT
     def put(self,request,id):
          try:
               todo = Todo.objects.get(id=id)
               serializers = TodoSerializer(todo,data=request.data,partial=True)
               return Response(serializers.data,status=status.HTTP_200_OK)
          except Exception as e:
               return Response({"Error":str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
          
#DELETE
     def delete(self,request,id):
          try:
               todo = Todo.objects.get(id=id)
               todo.delete()
               return Response({"message:""Todo Deleted Successfully"},status=status.HTTP_200_OK)
          except Exception as e:
               return Response({"Error":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class CompleteView(APIView):
     def put(self,request,id):
         try:
              todo = Todo.objects.get(id=id)
              todo.completed = True
              return Response({"message":f"{todo.title} updated successfully"})
         except Exception as e:
              return Response({"Error":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
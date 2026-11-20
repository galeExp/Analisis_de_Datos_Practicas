A=[[1,2,3],
   [4,5,6],
   [7,8,9]
   ]
def sumar_diagonal(A: list[list[int]], i: int = 0) -> int:
    if i >= len(A) or i >= len(A[i]):
        return 0
    return A[i][i] + sumar_diagonal(A, i + 1)

print(sumar_diagonal([[1,2,3],[4,5,6], [7,8,9]]))  

    
#def diagonal(suma):
#    suma=[[A[i][j]for j in range (len(A[0]))]for i in range(len(A))]
#    print(suma)
#print (diagonal([[1,2,3],[4,5,6], [7,8,9]]))

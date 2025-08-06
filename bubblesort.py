def bubblesort(arr):
    n=len(arr)
    for i in range(n-1,-1,-1):
        for j in range(i):
            if(arr[i]>arr[i+1]):
                arr[j],arr[j+1]=arr[j+1],arr[j]
        return arr        
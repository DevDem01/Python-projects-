class sort:

      def  bubbleSort(arr):
           n=len(arr)
           for i in range(n-1):
                for j in range(n-1-i):
                     if(arr[j]>arr[j+1]):
                          arr[j],arr[j+1]=arr[j+1],arr[j]
           
  
      def selectionSort(arr):
           n=len(arr)
           for i in range(n-1):
                minIndex=i
                for j in range(i+1,n):
                     if(arr[j]<arr[minIndex]):
                          minIndex=j
                if(i is not minIndex):
                     arr[i],arr[minIndex]=arr[minIndex],arr[i]
      
      def insertionSort(arr):
           for i in range(1,len(arr)):
                temp=arr[i]
                j=i-1
                while(j>-1 and temp<arr[j]):
                     arr[j+1]=arr[j]
                     arr[j]=temp
                     j-=1
                     
       

    
      def mergeSort(arr): 
           if(len(arr)<=1):
                return arr
           mid=len(arr)//2
           sortedLeft=sort.mergeSort(arr[:mid])
           sortedRight=sort.mergeSort(arr[mid:])
           sorted=sort.merge(sortedLeft,sortedRight)
           return sorted 
          
      
      def merge(left,right):
          result=[]
          i=0
          j=0
          while(i<len(left) and j<len(right)):
                if(left[i]<right[j]):
                     result.append(left[i])
                if(right[j]<left[i]):
                     result.append(right[j])
          result.extend(left[i:])
          result.extend(right[r:])
          return result
       
      def swap(arr,swapIndex,swap):
           arr[swapIndex],arr[swap]=arr[swap],arr[swapIndex]
     
      def pivot(arr,pivotIndex,endindex):
           swapIndex=pivotIndex
           for i in range(pivotIndex+1,endindex+1):
                  if(arr[i]<arr[pivotIndex]):
                     swapIndex+=1
                     sort.swap(arr,swapIndex,i)
          
           sort.swap(arr,pivotIndex,swapIndex)
           return swapIndex
      def quickSortHelper(arr,left,right):
           if(left<right):
                pivotIndex=sort.pivot(arr,left,right)
                sort.quickSortHelper(arr,left,pivotIndex-1)
                sort.quickSortHelper(arr,pivotIndex+1,right)
          
      def quickSort(arr):
           sort.quickSortHelper(arr,0,len(arr)-1)
     


# arr=[8,4,5,6,9,2]                    


# print(arr)
# sort.quickSort(arr)
# print(arr)
    
           

               
# arr=[8,4,7,5,9,2]
# print(arr)
# sort.selectionSort(arr)
# print(arr)
# print()

lis=[9,12,6,47,3,5]
print(lis)
sort.bubbleSort(lis)
print(lis)
print()


# vav=[10,9,55,2,4]
# print(vav)
# sort.insertionSort(vav)
# print(vav)
# print()

# mer=[10,5,78,6,45,1]
# print(mer)
# mer=sort.mergeSort(mer)
# print(mer)



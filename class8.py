class one:
    def show(self):
        a=[]
        for i in range(2):
            row=[]
            for j in range(2):
                row.append(int(input("Enter the number for array")))
            a.append(row)
        for i in range(2):
            for j in range(2):
                print(a[i][j],end=" ")  
        print()  
                

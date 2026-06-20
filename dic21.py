myfamily = {
  "parent1" : {
      
      "child1":{
          "name":"ajay",
          "class":"2nd"
      }
      
  },
  "parent2": {
         "abc1":{"age0":5,
                 "age1":8
                 },
         
         "child2":{
          "name":"vijay",
          "class":"3rd"
      }
   
  },
  "parent3" : {
      
      "child3":{
          "name":"sanjay",
          "class":"6th"
      }
   
  }
}
for x,obj in myfamily.items():
    print(x)
    for y in obj:
        print(y+':',obj[y])


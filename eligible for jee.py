
while True:
    num=500
    print( "full marks =",num)
    a=int(input("enter the marks obtained ="))
    x=int((a/num)*100)
    print("ur percentage calculate by code:",x)
    if x>=75:
      print("yes ur eligible for jee 2027")
    if x<=75:
        print("sorry!try next year")
    if x==100:
        print("u are a elite")
     

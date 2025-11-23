import math
def minimax(currdepth,nodeval,maxterm,scr,targetdepth):
    if(currdepth==targetdepth):
        return scr[nodeval]
    if (maxterm):
        return max(minimax(currdepth+1,nodeval*2,False,scr,targetdepth),
                   minimax(currdepth+1,nodeval*2+1,False,scr,targetdepth))
    else:
        return min(minimax(currdepth+1,nodeval*2,True,scr,targetdepth),
                   minimax(currdepth+1,nodeval*2,True,scr,targetdepth))

scr=tuple()#scr score hai
x=int(input("Enter Number of Nodes:"))
for i in range(x):
    y=int(input("Enter Leaf Value:"))
    scr.append(y)
targetdepth=math.log(len(scr),2)
currdepth=int(input("Enter Current Depth:"))
nodeval=int(input("Enter Node Value:"))
maxterm=True
print("The Answer is :",end=" ")
ans=minimax(currdepth,nodeval,maxterm,scr,targetdepth)
print(ans)

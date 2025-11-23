graph={'1':['4','2'],'2':['3','8','5'],'3':['10','9'],'4':['3'],'5':['6','7'],'6':[],
       '7':['8'],'8':[],'9':[],'10':[]}
visited=set()
def dfs(visited,graph,root):
    if root not in visited:
        print(root,end="->")
        visited.add(root)
        for neighbour in graph[root]:
            dfs(visited,graph,neighbour)
dfs(visited,graph,'1')



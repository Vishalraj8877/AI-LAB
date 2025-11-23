n = int(input("Enter Number of nodes: "))
graph = dict()

for i in range(n):
    k = input(f"Enter Key for node {i+1}: ")
    value = input(f"Enter Node Connected with the node{k}: ").split()
    graph[k] = value

print("\nFinal Graph You have Entered:")
print(graph)
root=input("Enter the value of root:\n")
print("\nGraph after DFS traversal is:")
visited=set()
print("\n Graph After Traversal is")
def dfs(visited,graph,root):
    if root not in visited:
        print(root,end="->")
        visited.add(root)
        for neighbour in graph[root]:
            dfs(visited,graph,neighbour)
dfs(visited,graph,root)


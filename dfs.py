#Graph represented as an adjecency list adjecencylist 
graph ={
    'A' :['B','c'],
    'B' :['D','E'],
    'C' :['F',''],
    'D' :[''],
    'E' :['F',''],
    'F' :['']
}
# Set to keep track of vision of visited nodes
visited =set()
# DFS function 
def dfs(node):
    if node not in visited:
        print(node, end="")
        visited.add(node)

        for neighbor in graph[node]:
            dfs(neighbor)
#Strat DEF traversal from A 
print("Ddfs Traversal:")
dfs('A')
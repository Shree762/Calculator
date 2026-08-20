#Graph represented as an adjacency list  
graph ={
    'A' :['B','C'],
    'B' :['D','E'],
    'C' :['F'],
    'D' :[],
    'E' :['F'],
    'F' :[]
}

print("DFS Traversal:")
dfs('A')
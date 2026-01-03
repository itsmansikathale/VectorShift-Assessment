from fastapi import FastAPI
from typing import List, Dict

app = FastAPI()

@app.get('/')
def read_root():
    return {'Ping': 'Pong'}

@app.post('/pipelines/parse')
def parse_pipeline(pipeline: Dict):
    nodes = pipeline.get("nodes", [])
    edges = pipeline.get("edges", [])

    num_nodes = len(nodes)
    num_edges = len(edges)


    # DAG check using Kahn's algorithm
    graph = {}
    in_degree = {}


    for node in nodes:
        node_id = node["id"]
        graph[node_id] = [] 
        in_degree[node_id] = 0 

    for edge in edges:
        src = edge["source"]
        tgt = edge["target"]    
        graph[src].append(tgt)
        in_degree[tgt] +=1

    queue = [n for n in in_degree if in_degree[n] == 0]    
    visited = 0

    while queue:
        current = queue.pop(0)
        visited += 1 
        for neighbor in graph[current]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)


    is_dag = visited == num_nodes


        


    return {
        "num_node": num_nodes,
        "num_edges": num_edges,
        "is_dag": is_dag
    }

import json
import os

from interval import interval
from tree import tree
from tree_node import tree_node, Week, Day

def interval_to_dict(interval_object):
    return {"start": interval_object._start.strftime("%H:%M"),
            "end": interval_object._end.strftime("%H:%M")}

def node_to_dict(node):
    if node is None:
        return None
    
    return {
        "id": node.id,
        "name": node.name,
        "week": node.week.value,
        "day":node.day.value,
        "interval":interval_to_dict(node.interval),
        "height":node.height,
        "left":node_to_dict(node.left),
        "right":node_to_dict(node.right),
     
    }


def tree_to_dict(tree_object):
    return{
        "name": tree_object.name,
        "root": node_to_dict(tree_object._root)
    }
# just for preventing of errors
tree_1 = tree()
tree_2 = tree()
trees = [tree_1,tree_2]


def save_trees(tress):
    os.makedirs("saved_tress", exist_ok=True)
    
    for current_tree in tress:
        data = tree_to_dict(current_tree)
        
        filename = current_tree.name + ".json"
        filepath = os.path.join("saved_trees", filename)
        
        with open(filepath, "w") as file:
            json.dump(data, file, indent=4)
            
            
            
def dict_to_interval(data):
    start = data["start"].split(":")
    start_hr = int(start[0])
    start_min = int(start[1])
    
    end = data["end"].split(":")
    end_hr = int(end[0])
    end_min = int(end[1])
    
    return interval(start_hr, start_min, end_hr, end_min)

def dict_to_node(data):
    if data is None:
        return None
    
    node = tree_node(
        data["id"],
        data["name"],
        data["week"],
        data["day"],
        dict_to_interval(data["interval"]) 
        
    )
    
    node.left = dict_to_node(data["left"])
    node.right = dict_to_node(data["right"])
    
    node.height = data["height"]

    return node


def dict_to_tree(data):
    new_tree = tree(data["name"])
    new_tree._root = dict_to_node(data["root"])

    return new_tree

def load_trees():
    trees = []
    
    if not os.path.exists("saved_tress"):
        return trees

    for filename in os.listdir("saved_trees"):
        if not filename.endswith(".json"):
            continue
        
        filepath = os.path.join("saved_trees", filename)
        
        with open(filepath, "r") as file:
            data = json.load(file)
        
        trees.append(dict_to_tree(data))
    
    return trees
        
        
    
    
    
     
            
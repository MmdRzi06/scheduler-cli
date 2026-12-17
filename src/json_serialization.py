from interval import interval
from tree_node import tree_node, Week, Day
from tree import tree
from pathlib import Path
import json

def _interval_to_dict(interval: interval):
	return {"start": interval._start.strftime("%H:%M"),
			"end": interval._end.strftime("%H:%M")}

def _dict_to_interval(data: dict) -> interval:
	start = data["start"].split(":")
	start_hr = int(start[0])
	start_min = int(start[1])

	end = data["end"].split(":")
	end_hr = int(end[0])
	end_min = int(end[1])

	return interval(start_hr, start_min, end_hr, end_min)

def _tree_node_to_dict(node):
	if node is None:
		return None

	return {
		"id": node.id,
		"name": node.name,
		"week": node.week.value,
		"day":node.day.value,
		"window":_interval_to_dict(node.window),
		"height":node._height,
		"left":_tree_node_to_dict(node.left),
		"right":_tree_node_to_dict(node.right),
	}

def _dict_to_tree_node(data: dict) -> tree_node:
	if data is None:
		return None

	id = data["id"]
	name = data["name"]
	week = Week(data["week"])
	day = Day(data["day"])
	window = _dict_to_interval(data["window"])
	
	node = tree_node( id, name, week, day, window)

	node.left = _dict_to_tree_node(data["left"])
	node.right = _dict_to_tree_node(data["right"])

	node._height = data["height"]

	return node

def _tree_to_dict(tree: tree):
	return{
		"name": tree.name,
		"root": _tree_node_to_dict(tree._root)
	}

def _dict_to_tree(data: dict) -> tree:
	t = tree(data["name"])
	t._root = _dict_to_tree_node(data["root"])
	return t

def write_trees_to_file(filepath: Path, trees: dict) -> None:
	with filepath.open("w") as file:
		json.dump(trees, file, default=_tree_to_dict, indent=4)
		
def get_trees_from_file(filepath: Path) -> dict:
	with filepath.open("r") as file:
		content = file.read().strip()

		if not content:
			return {}

		data = json.loads(content)

	trees = {}
	for key, value in data.items():
		trees[key] = _dict_to_tree(value)

	return trees

def write_id_counter_to_file(filepath: Path, id_counter: int) -> None:
	filepath.write_text(str(id_counter))

def get_id_counter_from_file(filepath: Path) -> int:
	data = filepath.read_text()
	if data:
		return int(data)
	else:
		return 0
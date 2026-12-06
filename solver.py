import tree_builder


'''

def bfs(tree: Tree, goal: str): 

    return path 


'''










if __name__ == "main":

    start_word = argparse[0]
    words = tree_builder.load_words()

    tree = tree_builder.build_tree(start_word)

    path = bfs(tree, "poop")

    print(f"Optimal path is {len(path)} steps. Optimal trajectory: {path}")


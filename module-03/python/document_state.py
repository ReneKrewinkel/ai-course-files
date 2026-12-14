transitions = {'uploaded': ['indexing', 'deleting'], 'indexing': ['indexed', 'failed'], 'indexed': ['updating', 'deleting'], 'updating': ['indexed', 'update_failed'], 'failed': ['indexing', 'deleting'], 'update_failed': ['updating', 'indexed'], 'deleting': ['deleted', 'delete_failed'], 'delete_failed': ['deleting'], 'deleted': []}

def can_transition(current,next_status):
    return next_status in transitions.get(current,[])

if __name__ == "__main__":
    print(can_transition("uploaded","indexing"),can_transition("uploaded","indexed"))

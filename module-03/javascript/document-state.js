const transitions = {"uploaded": ["indexing", "deleting"], "indexing": ["indexed", "failed"], "indexed": ["updating", "deleting"], "updating": ["indexed", "update_failed"], "failed": ["indexing", "deleting"], "update_failed": ["updating", "indexed"], "deleting": ["deleted", "delete_failed"], "delete_failed": ["deleting"], "deleted": []};
export const canTransition = (current,next) => Object.hasOwn(transitions,current) && transitions[current].includes(next);
console.log(canTransition("uploaded","indexing"),canTransition("uploaded","indexed"));

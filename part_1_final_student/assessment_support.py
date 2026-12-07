"""Part 1 support-function shells; practice implementations may be reused."""

from math import isfinite


def tags_for(resource):
    """Return distinct tags; missing or None tags mean an empty set."""
    # TODO: Complete or adapt the corresponding practice helper.
    raw_tags = resource.get("tags")
    if not raw_tags:
        return set()
    return set(raw_tags)


def validate_weights(weights):
    """Reject nonnumeric, Boolean, negative or nonfinite weights with ValueError."""
    # TODO: Complete or adapt the corresponding practice helper.
    for w in weights.values():
        if not isinstance(w, (int, float)) or isinstance(w, bool) or w < 0 or not isfinite(w):
            raise ValueError("Invalid weight: {}".format(w))


def require_limit(k):
    """Require a nonnegative integer limit, excluding Booleans; otherwise raise ValueError."""
    # TODO: Complete or adapt the corresponding practice helper.
    if not isinstance(k, int) or isinstance(k, bool) or k < 0:
        raise ValueError("Invalid limit: {}".format(k))


def validate_route_request(graph, start, goal, blocked):
    """Reject unknown endpoints, blocked names or adjacency references with ValueError."""
    # TODO: Complete or adapt the corresponding practice helper.
    required_nodes = {start, goal}
    for node in required_nodes:
        if node not in graph:
            raise ValueError("Unknown endpoint: {}".format(node))
    for node in blocked:
        if node not in graph:
            raise ValueError("Unknown blocked name: {}".format(node))
    for node, neighbors in graph.items():
        for neighbor in neighbors:
            if neighbor not in graph:
                raise ValueError("Unknown adjacency reference: {}".format(neighbor))
    return True

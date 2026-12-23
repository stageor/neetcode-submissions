class CacheNode(object):
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.previous = None
        self.next = None


class LRUCache(object):

    def __init__(self, capacity):
        self.capacity = capacity
        self.node_for_key = {}

        # two placeholder ends: oldest side on the left, newest side on the right
        self.oldest_end = CacheNode(0, 0)
        self.newest_end = CacheNode(0, 0)
        self.oldest_end.next = self.newest_end
        self.newest_end.previous = self.oldest_end

    def unlink(self, node):
        node.previous.next = node.next
        node.next.previous = node.previous

    def add_as_newest(self, node):
        node_before = self.newest_end.previous
        node_before.next = node
        node.previous = node_before
        node.next = self.newest_end
        self.newest_end.previous = node

    def get(self, key):
        key_missing = (key not in self.node_for_key)
        if key_missing:
            return -1

        node = self.node_for_key[key]
        # just used, so move it to the newest end
        self.unlink(node)
        self.add_as_newest(node)
        return node.value

    def put(self, key, value):
        key_already_there = (key in self.node_for_key)
        if key_already_there:
            self.unlink(self.node_for_key[key])

        new_node = CacheNode(key, value)
        self.node_for_key[key] = new_node
        self.add_as_newest(new_node)

        over_capacity = (len(self.node_for_key) > self.capacity)
        if over_capacity:
            least_recently_used = self.oldest_end.next
            self.unlink(least_recently_used)
            del self.node_for_key[least_recently_used.key]
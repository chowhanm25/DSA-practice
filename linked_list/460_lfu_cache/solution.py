from collections import defaultdict, OrderedDict


class LFUCache(object):

    def __init__(self, capacity):
        self.capacity = capacity
        self.key_to_value = {}
        self.key_to_count = {}                         # times each key was used
        self.count_to_keys = defaultdict(OrderedDict)  # oldest key first
        self.lowest_count = 0

    def get(self, key):
        if key not in self.key_to_value:
            return -1

        old_count = self.key_to_count[key]
        new_count = old_count + 1
        self.key_to_count[key] = new_count

        del self.count_to_keys[old_count][key]         # leave old group
        self.count_to_keys[new_count][key] = None      # join new group

        if not self.count_to_keys[self.lowest_count]:  # lowest group empty?
            self.lowest_count = new_count

        return self.key_to_value[key]

    def put(self, key, value):
        if key in self.key_to_value:
            self.get(key)                              # increases the count
            self.key_to_value[key] = value             # save new value
            return

        if len(self.key_to_value) == self.capacity:    # cache is full
            lowest_group = self.count_to_keys[self.lowest_count]
            key_to_remove, _ = lowest_group.popitem(last=False)  # oldest
            del self.key_to_value[key_to_remove]
            del self.key_to_count[key_to_remove]

        self.key_to_value[key] = value
        self.key_to_count[key] = 1
        self.count_to_keys[1][key] = None
        self.lowest_count = 1

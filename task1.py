import random
import time
from collections import OrderedDict

class LRUCache:
    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)

        self.cache[key] = value


        # remove old
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)

    def __init__(self, capacity: int = 1000):
        self.cache = OrderedDict()
        self.capacity = capacity

cache = LRUCache(1000)

def range_sum_no_cache(array, left, right):
    return sum(array[left:right + 1])

def update_no_cache(array, index, value):
    array[index] = value

def range_sum_with_cache(array, left, right):
    key = (left, right)

    cached_result = cache.get(key)
    
    if cached_result != -1:
        return cached_result
    
    calculated_sum = sum(array[left:right + 1])
    cache.put(key, calculated_sum)
    return calculated_sum

def update_with_cache(array, index, value):
    array[index] = value
    
    # invalidation
    keysToDelete = []
    for key in cache.cache.keys():
        left, right = key
        if left <= index <= right:
            keysToDelete.append(key)
            
    for key in keysToDelete:
        del cache.cache[key]


def make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03):
    hot = [(random.randint(0, n//2), random.randint(n//2, n-1))
           for _ in range(hot_pool)]
    queries = []
    for _ in range(q):
        if random.random() < p_update:        # ~3% запитів — Update
            idx = random.randint(0, n-1)
            val = random.randint(1, 100)
            queries.append(("Update", idx, val))
        else:                                 # ~97% — Range
            if random.random() < p_hot:       # 95% — «гарячі» діапазони
                left, right = random.choice(hot)
            else:                             # 5% — випадкові діапазони
                left = random.randint(0, n-1)
                right = random.randint(left, n-1)
            queries.append(("Range", left, right))
    return queries

if __name__ == "__main__":
    N = 100000
    Q = 50000

    base_array = [random.randint(1, 100) for _ in range(N)]
    
    array_for_no_cache = base_array.copy()
    array_for_cache = base_array.copy()

    queries = make_queries(N, Q)

    # no cache
    start_time_no_cache = time.time()


    for query in queries:
        if query[0] == "Range":
            range_sum_no_cache(array_for_no_cache, query[1], query[2])
            
        elif query[0] == "Update":
            update_no_cache(array_for_no_cache, query[1], query[2])

    time_no_cache = time.time() - start_time_no_cache

    # cache enabled
    start_time_cache = time.time()
    
    for query in queries:

        if query[0] == "Range":
            range_sum_with_cache(array_for_cache, query[1], query[2])
        elif query[0] == "Update":
            update_with_cache(array_for_cache, query[1], query[2])
    
    time_with_cache = time.time() - start_time_cache

    speedup = time_no_cache / time_with_cache if time_with_cache > 0 else float('inf')

    print(f"Без кешу : {time_no_cache}   с")
    print(f"LRU-кеш  : {time_with_cache} с  (прискорення ×{speedup:.1f})")
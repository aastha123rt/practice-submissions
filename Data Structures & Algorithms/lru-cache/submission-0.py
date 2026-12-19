class LRUCache:

    def __init__(self, capacity: int):
     self.cap=capacity
     self.di=OrderedDict()

    def get(self, key: int) -> int:
        if key  not in self.di:
            return -1
        else:
            self.di.move_to_end(key)
        return self.di[key]
        
        

    def put(self, key: int, value: int) -> None:
        if key in self.di:
            self.di.move_to_end(key)
        self.di[key]=value
        if len(self.di)>self.cap:
            self.di.popitem(last=False)
        
        

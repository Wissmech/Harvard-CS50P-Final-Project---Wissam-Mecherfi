



class Jar:
    def __init__(self, capacity,size = 0):
            self.jar = []          # i decided to use a list for the 'structure' of the jar
            self.capacity = capacity
            self.size = size

    def __str__(self):
        return len(self.jar)*"🍪"

    def deposit(self, n):
        if n+len(self.jar)>self.capacity:
            raise ValueError
        else:
            for i in range(n):
                self.jar.append("🍪")
            self.size += n

    def withdraw(self, n):
        if len(self.jar)-n<0:
            raise ValueError
        else:
            for i in range(n): self.jar.pop()
            self.size -= n


    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self,capacity):
        try:
            if capacity<0:     #if isinstance(int,capacity) == False -> there will be a TypeError here
                raise ValueError()   #if isinstance(int,capacity) == True and capacity<0 -> there will be a ValueError
            self._capacity = capacity
        except (ValueError,TypeError):
            raise ValueError


    ########



    @property
    def size(self):
        return self._size

    @size.setter
    def size(self,size):
        if size>self.capacity:
            raise ValueError
        self._size = size

def main():
    cookie_jar = Jar(12)
    cookie_jar.deposit(5)
    cookie_jar.withdraw(3)
    print(cookie_jar.capacity)
    print(cookie_jar)
    print(cookie_jar.size)


if __name__ == "__main__":
    main()

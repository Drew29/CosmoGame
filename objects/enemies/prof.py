from objects.enemy import Enemy

class Prof(Enemy):
    def __init__(self):
        super().__init__(40, 2, 1, 10, {"Mathematical Induction": [5, 1], "chid": [2, 4], "O(n^5)": [1, 10]}, ["Monster"], 300)
        #self.items = items
        self.name = "Dr. Crandall"
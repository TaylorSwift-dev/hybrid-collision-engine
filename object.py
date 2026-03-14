import random

class CircleObject:

    def __init__(self, width, height):

        self.radius = random.randint(8,18)

        self.x = random.randint(self.radius, width-self.radius)
        self.y = random.randint(self.radius, height-self.radius)

        self.vx = random.choice([-3,-2,-1,1,2,3])
        self.vy = random.choice([-3,-2,-1,1,2,3])

        self.trail = []

    def move(self, width, height):

        self.x += self.vx
        self.y += self.vy

        if self.x-self.radius < 0 or self.x+self.radius > width:
            self.vx *= -1

        if self.y-self.radius < 0 or self.y+self.radius > height:
            self.vy *= -1

        self.trail.append((self.x,self.y))

        if len(self.trail) > 15:
            self.trail.pop(0)
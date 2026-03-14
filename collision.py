import math

def detect_collision(a,b):

    dx = a.x - b.x
    dy = a.y - b.y

    distance = math.sqrt(dx*dx + dy*dy)

    return distance < a.radius + b.radius
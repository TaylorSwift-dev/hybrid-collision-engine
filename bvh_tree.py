from collision import detect_collision

class BVHNode:

    def __init__(self, objects):

        self.objects = objects
        self.left = None
        self.right = None

        self.min_x = min(o.x-o.radius for o in objects)
        self.max_x = max(o.x+o.radius for o in objects)

        self.min_y = min(o.y-o.radius for o in objects)
        self.max_y = max(o.y+o.radius for o in objects)


def build_bvh(objects):

    if len(objects) <= 2:
        return BVHNode(objects)

    objects = sorted(objects, key=lambda o:o.x)

    mid = len(objects)//2

    node = BVHNode(objects)

    node.left = build_bvh(objects[:mid])
    node.right = build_bvh(objects[mid:])

    return node


def draw_bvh(node, screen, pygame):

    rect = pygame.Rect(
        int(node.min_x),
        int(node.min_y),
        int(node.max_x-node.min_x),
        int(node.max_y-node.min_y)
    )

    pygame.draw.rect(screen,(0,0,255),rect,1)

    if node.left:
        draw_bvh(node.left,screen,pygame)

    if node.right:
        draw_bvh(node.right,screen,pygame)


def bvh_collisions(node, collisions):

    if node.left is None and node.right is None:

        objs = node.objects

        for i in range(len(objs)):
            for j in range(i+1,len(objs)):

                if detect_collision(objs[i],objs[j]):
                    collisions.append((objs[i],objs[j]))

        return

    if node.left:
        bvh_collisions(node.left,collisions)

    if node.right:
        bvh_collisions(node.right,collisions)
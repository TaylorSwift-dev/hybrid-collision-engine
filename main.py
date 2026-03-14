import pygame
import time
from concurrent.futures import ThreadPoolExecutor

from object import CircleObject
from spatial_grid import SpatialGrid
from bvh_tree import build_bvh, bvh_collisions


WIDTH = 1000
HEIGHT = 700

pygame.init()

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Advanced Hybrid Collision Engine")

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial",18)


objects = []

NUM_OBJECTS = 200

for i in range(NUM_OBJECTS):
    objects.append(CircleObject(WIDTH,HEIGHT))


grid = SpatialGrid(WIDTH, HEIGHT, 120)

executor = ThreadPoolExecutor()

heatmap = {}


def process_cell(cell_objects):

    local_collisions = []

    if len(cell_objects) < 2:
        return local_collisions

    bvh = build_bvh(cell_objects)

    bvh_collisions(bvh, local_collisions)

    return local_collisions


running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_a:
                objects.append(CircleObject(WIDTH,HEIGHT))

            if event.key == pygame.K_r and len(objects) > 0:
                objects.pop()


    screen.fill((30,30,30))


    for obj in objects:
        obj.move(WIDTH,HEIGHT)


    grid.clear()

    for obj in objects:
        grid.add_object(obj)


    start = time.time()

    futures = []

    for cell_objects in grid.grid.values():
        futures.append(executor.submit(process_cell, cell_objects))


    collisions = []

    for f in futures:
        collisions.extend(f.result())

    end = time.time()

    detection_time = (end-start)*1000


    for a,b in collisions:

        key = (int(a.x//20), int(a.y//20))

        if key not in heatmap:
            heatmap[key] = 0

        heatmap[key] += 1


    for (gx,gy),count in heatmap.items():

        intensity = min(255, count*5)

        rect = pygame.Rect(gx*20, gy*20, 20, 20)

        pygame.draw.rect(screen,(intensity,0,0),rect)


    for obj in objects:

        for point in obj.trail:
            pygame.draw.circle(screen,(100,100,255),(int(point[0]),int(point[1])),2)

        pygame.draw.circle(
            screen,
            (0,255,0),
            (int(obj.x),int(obj.y)),
            obj.radius
        )


    for a,b in collisions:

        pygame.draw.circle(
            screen,
            (255,0,0),
            (int(a.x),int(a.y)),
            a.radius
        )

        pygame.draw.circle(
            screen,
            (255,0,0),
            (int(b.x),int(b.y)),
            b.radius
        )


    for x in range(0, WIDTH, grid.cell_size):
        pygame.draw.line(screen,(60,60,60),(x,0),(x,HEIGHT))

    for y in range(0, HEIGHT, grid.cell_size):
        pygame.draw.line(screen,(60,60,60),(0,y),(WIDTH,y))


    info1 = font.render(f"Objects: {len(objects)}",True,(255,255,255))
    info2 = font.render(f"Collisions: {len(collisions)}",True,(255,255,255))
    info3 = font.render("Hybrid Engine: Grid + BVH + Parallel",True,(255,255,255))
    info4 = font.render(f"Detection Time: {detection_time:.2f} ms",True,(255,255,255))
    info5 = font.render(f"FPS: {int(clock.get_fps())}",True,(255,255,255))
    info6 = font.render("Press A to add objects | R to remove",True,(255,255,255))

    screen.blit(info1,(10,10))
    screen.blit(info2,(10,30))
    screen.blit(info3,(10,50))
    screen.blit(info4,(10,70))
    screen.blit(info5,(10,90))
    screen.blit(info6,(10,110))


    pygame.display.flip()

    clock.tick(60)

pygame.quit()
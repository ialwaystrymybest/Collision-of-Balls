import pygame
import sys

pygame.init()

width , height = 800 , 600

screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Basic Physics Engine")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# Classes
class Circle:
    def __init__(self,position,velocity,radius, mass):
        self.position = pygame.math.Vector2(position)
        self.velocity = pygame.math.Vector2(velocity)
        self.radius = radius
        self.mass = mass

        # Constants
        self.gravity = pygame.math.Vector2(0, 0.5)
        self.elasticity = 0.8
        self.air_friction = 0.997
        self.ground_friction = 0.99

    def update(self):
        self.velocity += self.gravity
        self.velocity *= self.air_friction

        self.position += self.velocity

        # Collisions
        if self.position.y + self.radius >= height:
            self.position.y = height - self.radius
            self.velocity.y *= -self.elasticity
            self.velocity.x *= self.ground_friction

        if self.position.x + self.radius >= width:
            self.position.x = width - self.radius
            self.velocity.x *= -self.elasticity
            self.velocity.y *= self.ground_friction

        if self.position.x <= self.radius:
            self.position.x = self.radius
            self.velocity.x *= -self.elasticity
            self.velocity.y *= self.ground_friction

        if self.position.y <= self.radius:
            self.position.y = self.radius
            self.velocity.y *= -self.elasticity
            self.velocity.x *= self.ground_friction


    def draw(self,screen):
        pygame.draw.circle(screen,(255,0,0),(int(self.position.x),int(self.position.y)),self.radius)

    def check_collision(self,other):
        relative_pos = other.position - self.position
        distance = relative_pos.length()
        return distance <= (other.radius + self.radius)

    def resolve_collision(self,other):
        relative_pos = other.position - self.position
        distance = relative_pos.length()

        if distance == 0:
            distance = 0.1

        overlap = (self.radius + other.radius) - distance
        correction = (overlap/2)*(relative_pos/distance)    #To be viewed later on

        # Unit normal and tangent vectors
        un = relative_pos / distance
        ut = pygame.math.Vector2(-un.y, un.x)

        self.position -= correction
        other.position += correction

        # Scalar projections of velocities onto normal and tangent vectors
        v1n = un.dot(self.velocity)
        v1t = ut.dot(self.velocity)
        v2n = un.dot(other.velocity)
        v2t = ut.dot(other.velocity)

        if v1n - v2n < 0:
            return

        # New normal velocities using 1D elastic collision formulas
        m1 , m2 = self.mass , other.mass
        v1n_new = (v1n * (m1 - m2) + 2 * m2 * v2n) / (m1 + m2)
        v2n_new = (v2n * (m2 - m1) + 2 * m1 * v1n) / (m1 + m2)

        # Convert scalar components back into vectors and update velocities
        self.velocity = (v1n_new * un) + (v1t * ut)
        other.velocity = (v2n_new * un) + (v2t * ut)



balls = [
    Circle((90, 20), (5, 2), 30, 7),
    Circle((142, 456), (0.24, -0.51), 25, 6),
    Circle((190,200),(-10,-10),27,7)
    ]

# Sample balls

#     Circle((628, 112), (-0.15, 0.32), 3, 1.5),
#     Circle((354, 289), (0.42, -0.05), 5, 2.5),
#     Circle((210, 510), (-0.3, 0.18), 3, 1.5),
#     Circle((587, 223), (0.15, -0.47), 6, 3.0),
#     Circle((94, 441), (-0.12, 0.33), 4, 2.0),
#     Circle((730, 112), (0.55, -0.24), 3, 1.5),
#     Circle((320, 298), (-0.1, 0.1), 5, 2.5),
#     Circle((450, 67), (0.28, -0.25), 3, 1.5),
#     Circle((180, 389), (-0.42, 0.45), 6, 3.0),
#     Circle((612, 56), (0.14, -0.61), 4, 2.0),
#     Circle((128, 242), (-0.45, 0.22), 3, 1.5),
#     Circle((654, 189), (0.32, -0.15), 5, 2.5),
#     Circle((210, 410), (-0.1, 0.28), 2, 1.0),
#     Circle((587, 323), (0.05, -0.37), 6, 3.0),
#     Circle((194, 341), (-0.22, 0.53), 4, 2.0),
#     Circle((530, 212), (0.15, -0.14), 3, 1.5),
#     Circle((420, 198), (-0.2, 0.3), 5, 2.5),
#     Circle((250, 167), (0.18, -0.45), 2, 1.0),
#     Circle((280, 489), (-0.32, 0.15), 6, 3.0),
#     Circle((342, 156), (0.44, -0.21), 4, 2.0),
#     Circle((528, 342), (-0.15, 0.42), 3, 1.5),
#     Circle((154, 89), (0.22, -0.05), 5, 2.5),
#     Circle((310, 510), (-0.3, 0.12), 2, 1.0),
#     Circle((487, 223), (0.15, -0.17), 6, 3.0),
#     Circle((294, 441), (-0.2, 0.13), 4, 2.0), Circle((630, 112), (0.35, -0.14), 3, 1.5),
#     Circle((520, 298), (-0.1, 0.1), 5, 2.5), Circle((350, 67), (0.18, -0.25), 2, 1.0),
#     Circle((480, 389), (-0.22, 0.35), 6, 3.0), Circle((112, 256), (0.34, -0.11), 4, 2.0),
#     Circle((428, 542), (-0.55, 0.22), 3, 1.5), Circle((254, 389), (0.12, -0.25), 5, 2.5),
#     Circle((410, 110), (-0.1, 0.18), 2, 1.0), Circle((387, 423), (0.25, -0.17), 6, 3.0),
#     Circle((494, 141), (-0.22, 0.23), 4, 2.0), Circle((130, 412), (0.45, -0.24), 3, 1.5),
#     Circle((220, 198), (-0.1, 0.4), 5, 2.5), Circle((650, 267), (0.18, -0.15), 2, 1.0),
#     Circle((580, 189), (-0.42, 0.15), 5, 2.5), Circle((212, 456), (0.24, -0.31), 4, 2.0),
#     Circle((128, 512), (-0.35, 0.12), 3, 1.5), Circle((454, 289), (0.12, -0.25), 5, 2.5),
#     Circle((510, 310), (-0.1, 0.48), 3, 1.5), Circle((287, 223), (0.35, -0.17), 6, 3.0),
#     Circle((394, 441), (-0.12, 0.13), 4, 2.0), Circle((430, 112), (0.15, -0.24), 3, 1.5),
#     Circle((120, 298), (-0.4, 0.1), 5, 2.5), Circle((250, 467), (0.58, -0.25), 3, 1.5),
#     Circle((380, 289), (-0.12, 0.45), 6, 3.0), Circle((512, 156), (0.14, -0.11), 4, 2.0),
#     Circle((628, 342), (-0.25, 0.22), 3, 1.5), Circle((154, 589), (0.42, -0.35), 5, 2.5),
#     Circle((410, 210), (-0.3, 0.18), 2, 1.0), Circle((187, 323), (0.15, -0.27), 6, 3.0),
#     Circle((594, 141), (-0.12, 0.53), 4, 2.0), Circle((230, 412), (0.15, -0.24), 3, 1.5),
#     Circle((620, 598), (-0.1, 0.1), 5, 2.5), Circle((450, 367), (0.48, -0.15), 2, 1.0),
#     Circle((180, 589), (-0.12, 0.25), 4, 2.0), Circle((412, 256), (0.34, -0.61), 4, 2.0),
#     Circle((228, 142), (-0.25, 0.12), 3, 1.5), Circle((354, 489), (0.12, -0.35), 5, 2.5),
#     Circle((610, 310), (-0.1, 0.28), 2, 1.0), Circle((187, 523), (0.15, -0.37), 6, 3.0),
#     Circle((294, 141), (-0.42, 0.33), 4, 2.0), Circle((430, 312), (0.25, -0.44), 3, 1.5),
#     Circle((520, 198), (-0.1, 0.1), 5, 2.5), Circle((150, 567), (0.28, -0.15), 2, 1.0),
#     Circle((280, 289), (-0.42, 0.35), 5, 2.5), Circle((612, 356), (0.44, -0.11), 4, 2.0),
#     Circle((428, 242), (-0.15, 0.42), 3, 1.5), Circle((254, 189), (0.12, -0.15), 5, 2.5),
#     Circle((110, 410), (-0.2, 0.12), 2, 1.0), Circle((587, 523), (0.25, -0.17), 6, 3.0)


running = True
collisions = 0

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((30,30,30))

    for i in range(len(balls)):
        balls[i].update()

        for j in range(i+1,len(balls)):
            if balls[i].check_collision(balls[j]):
                collisions += 1
                balls[i].resolve_collision(balls[j])

        balls[i].draw(screen)

    text = font.render(f"Collisions: {collisions}", True, (255, 255, 255))
    screen.blit(text,(50,50))

    pygame.display.flip()

pygame.quit()
sys.exit()


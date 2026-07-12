import pygame

from world import World
from block import Block


class Game:

    BASE_TILE_SIZE = 16

    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption("Procedural World")

        self.clock = pygame.time.Clock()
        self.running = True

        self.world = World()

        self.camera_x = 0
        self.camera_y = 0

        self.camera_speed = 8
        self.camera_zoom = 1.0 
        
        self.chunk_borders = False

    def run(self):
        while self.running:

            self.events()
            self.update()
            self.draw()

            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()

    def events(self):
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.MOUSEWHEEL:

                mouse_x, mouse_y = pygame.mouse.get_pos()

                old_zoom = self.camera_zoom

                if event.y > 0:
                    self.camera_zoom *= 1.1
                else:
                    self.camera_zoom /= 1.1

                self.camera_zoom = max(0.25, min(self.camera_zoom, 4.0))

                new_zoom = self.camera_zoom

                world_x = (mouse_x + self.camera_x) / old_zoom
                world_y = (mouse_y + self.camera_y) / old_zoom

                self.camera_x = world_x * new_zoom - mouse_x
                self.camera_y = world_y * new_zoom - mouse_y
            
            elif event.type == pygame.KEYDOWN:
                
                key = event.key
                
                if key == pygame.K_h:
                    self.chunk_borders = False if self.chunk_borders else True

    def update(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.camera_x -= self.camera_speed

        if keys[pygame.K_d]:
            self.camera_x += self.camera_speed

        if keys[pygame.K_w]:
            self.camera_y -= self.camera_speed

        if keys[pygame.K_s]:
            self.camera_y += self.camera_speed
                        
        fps = int(self.clock.get_fps())
        
        pygame.display.set_caption(f"{fps} FPS | Chunks: {len(self.world.chunks)}")

    def draw(self):
        self.screen.fill((0, 0, 0))

        tile_size = self.BASE_TILE_SIZE * self.camera_zoom

        CHUNK_SIZE = 16
        CHUNK_PIXELS = int(CHUNK_SIZE * tile_size)

        first_chunk_x = int(self.camera_x // CHUNK_PIXELS)
        first_chunk_y = int(self.camera_y // CHUNK_PIXELS)

        chunks_x = int(self.screen.get_width() // CHUNK_PIXELS + 2)
        chunks_y = int(self.screen.get_height() // CHUNK_PIXELS + 2)

        for chunk_y in range(first_chunk_y - 1, first_chunk_y + chunks_y):
            for chunk_x in range(first_chunk_x - 1, first_chunk_x + chunks_x):

                chunk = self.world.get_chunk(chunk_x, chunk_y)

                for local_y, row in enumerate(chunk.blocks):
                    for local_x, data in enumerate(row):

                        block, height = data

                        world_x = chunk_x * CHUNK_SIZE + local_x
                        world_y = chunk_y * CHUNK_SIZE + local_y

                        screen_x = int(world_x * tile_size - self.camera_x)
                        screen_y = int(world_y * tile_size - self.camera_y)

                        pygame.draw.rect(
                            self.screen,
                            self.get_color(block, height),
                            (
                                screen_x,
                                screen_y,
                                int(tile_size) + 1,
                                int(tile_size) + 1
                            )
                        )

                chunk_screen_x = int(chunk_x * CHUNK_PIXELS - self.camera_x)
                chunk_screen_y = int(chunk_y * CHUNK_PIXELS - self.camera_y)

                if self.chunk_borders:
                    pygame.draw.rect(
                        self.screen,
                        (0, 255, 255),
                        (
                            chunk_screen_x,
                            chunk_screen_y,
                            CHUNK_PIXELS,
                            CHUNK_PIXELS
                        ),
                        1
                    )
                    
    def blend_color(self, color1, color2, factor):
        r = int(color1[0] + (color2[0] - color1[0]) * factor)
        g = int(color1[1] + (color2[1] - color1[1]) * factor)
        b = int(color1[2] + (color2[2] - color1[2]) * factor)

        return (r, g, b)
    
    def get_color(self, block, height):

        if block == Block.WATER:
            if height == 3:
                return (25, 80, 180)
            elif height == 2:
                return (30, 90, 190)
            elif height == 0:
                return self.blend_color(
                    (40, 180, 40),
                    (40, 90, 220),
                    0.75
                )
            else:
                return (40, 90, 220)
            
        elif block == Block.SAND:
            if height == 2:
                return self.blend_color(
                    (40, 180, 40),
                    (220, 210, 120),
                    0.75
                )
            return (220, 210, 120)

        elif block == Block.GRASS:
            
            if height == 2:
                return self.blend_color(
                    (40, 180, 40),
                    (220, 210, 120),
                    0.5
                )

            if height > 0.4:
                return (50, 160, 50)

            return (40, 180, 40)

        elif block == Block.DIRT:
            return (130, 90, 60)

        elif block == Block.ROCK:

            if height == 3:
                return (100, 100, 100)

            elif height == 2:
                return (130, 130, 130)

            return (160, 160, 160)

        return (255, 0, 255)
from block import Block

class Chunk:

    def __init__(self, x, y, large_noise, medium_noise, small_noise):
        self.x = x
        self.y = y
        self.size = 16

        self.large_noise = large_noise
        self.medium_noise = medium_noise
        self.small_noise = small_noise

        self.blocks = [
            [0 for _ in range(self.size)]
            for _ in range(self.size)
        ]

        self.generate()

    def generate(self):
        for local_y in range(self.size):
            for local_x in range(self.size):

                world_x = self.x * self.size + local_x
                world_y = self.y * self.size + local_y

                continental_height = self.large_noise(
                    world_x / 800,
                    world_y / 800
                )

                regional_height = self.medium_noise(
                    world_x / 200,
                    world_y / 200
                )

                detail_height = self.small_noise(
                    world_x / 50,
                    world_y / 50
                )


                height = (
                    continental_height * 0.55 +
                    regional_height * 0.30 +
                    detail_height * 0.15
                )


                self.blocks[local_y][local_x] = self.is_block(height)
        
        self.generate_edges()
        
    def get_neighbors(self, x, y):
        neighbors = []

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        for dx, dy in directions:
            nx = x + dx
            ny = y + dy

            if 0 <= nx < self.size and 0 <= ny < self.size:
                neighbors.append(self.blocks[ny][nx])

        return neighbors
    
    def generate_edges(self):

        for y in range(self.size):
            for x in range(self.size):

                block, height = self.blocks[y][x]

                neighbors = self.get_neighbors(x, y)

                types = [
                    neighbor[0]
                    for neighbor in neighbors
                ]

                if block == Block.SAND:
                    if Block.GRASS in types:
                        self.blocks[y][x] = (
                            Block.SAND,
                            2
                        )
                
                if block == Block.GRASS:
                    if block.SAND in types:
                        self.blocks[y][x] = (
                            Block.GRASS,
                            2
                        )

                elif block == Block.WATER:
                    if Block.SAND in types:
                        self.blocks[y][x] = (
                            Block.WATER,
                            0
                        )

                elif block == Block.GRASS:
                    if Block.ROCK in types:
                        self.blocks[y][x] = (
                            Block.GRASS,
                            2
                        )

    def is_block(self, h):
        SEA_LEVEL = -0.05
        
        if h < -0.25:
            return (Block.WATER, 3)
        elif h < -0.15:
            return (Block.WATER, 2)
        elif h < SEA_LEVEL:
            return (Block.WATER, 1)
        elif h < -0.01:
            return (Block.SAND, 1)
        elif h < 0.65:
            return (Block.GRASS, 1)
        elif h < 0.7:
            return (Block.ROCK, 3)
        elif h < 0.85:
            return (Block.ROCK, 2)
        else:
            return (Block.ROCK, 1)
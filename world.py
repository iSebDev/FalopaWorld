from perlin import PerlinNoiseFactory
from chunk import Chunk
from block import Block


class World:

    def __init__(self):
        self.large_noise = PerlinNoiseFactory(2, octaves=5)
        self.medium_noise = PerlinNoiseFactory(2, octaves=4)
        self.small_noise = PerlinNoiseFactory(2, octaves=2)

        self.chunks = {}

        self.generate_world(32, 32)

    def generate_world(self, width, height):
        for chunk_y in range(height):
            for chunk_x in range(width):
                self.get_chunk(chunk_x, chunk_y)

    def get_chunk(self, x, y):
        if (x, y) not in self.chunks:
            self.chunks[(x, y)] = Chunk(
                x,
                y,
                self.large_noise,
                self.medium_noise,
                self.small_noise
            )

        return self.chunks[(x, y)]
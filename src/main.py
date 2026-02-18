import moderngl
import pygame
import numpy as np

from shader_helper import get_source
from PIL import Image

## BLOCK DATA ##
vertices = [
    # Front face
    -0.5, -0.5,  0.5,
     0.5, -0.5,  0.5,
     0.5,  0.5,  0.5,
    -0.5,  0.5,  0.5,

    # Back face
    -0.5, -0.5, -0.5,
    -0.5,  0.5, -0.5,
     0.5,  0.5, -0.5,
     0.5, -0.5, -0.5,

    # Left face
    -0.5, -0.5, -0.5,
    -0.5, -0.5,  0.5,
    -0.5,  0.5,  0.5,
    -0.5,  0.5, -0.5,

    # Right face
     0.5, -0.5, -0.5,
     0.5,  0.5, -0.5,
     0.5,  0.5,  0.5,
     0.5, -0.5,  0.5,

    # Top face
    -0.5,  0.5, -0.5,
    -0.5,  0.5,  0.5,
     0.5,  0.5,  0.5,
     0.5,  0.5, -0.5,

    # Bottom face
    -0.5, -0.5, -0.5,
     0.5, -0.5, -0.5,
     0.5, -0.5,  0.5,
    -0.5, -0.5,  0.5,
]

indices = [
    0, 1, 2,  2, 3, 0,        # Front
    4, 5, 6,  6, 7, 4,        # Back
    8, 9,10, 10,11, 8,        # Left
   12,13,14, 14,15,12,        # Right
   16,17,18, 18,19,16,        # Top
   20,21,22, 22,23,20         # Bottom
]


## PYGAME SETUP ##
pygame.init()
pygame.display.set_mode((800, 600), pygame.OPENGL | pygame.DOUBLEBUF)
pygame.display.set_caption("ModernGL Cube")
clock = pygame.time.Clock()

ctx = moderngl.create_context()
ctx.enable(moderngl.DEPTH_TEST)

prog = ctx.program(
    vertex_shader=get_source("shaders", "test.vert"),
    fragment_shader=get_source("shaders", "test.frag")
)

ibo = ctx.buffer(np.array(indices, dtype='i4').tobytes())
vbo = ctx.buffer(np.array(vertices, dtype='f4').tobytes())
vao = ctx.vertex_array(
    prog,
    [(vbo, '3f', 'in_pos')],
    index_buffer=ibo,
)

fbo = ctx.simple_framebuffer((512, 512))


def main():
    running = True

    while(running):
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        ctx.clear(0.1, 0.1, 0.1)
        vao.render(moderngl.TRIANGLES)

        pygame.display.flip()
    
    pygame.quit()



if __name__ == '__main__':
    main()


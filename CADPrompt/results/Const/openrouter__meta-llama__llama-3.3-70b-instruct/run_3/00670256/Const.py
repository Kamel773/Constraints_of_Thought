from cadquery import cq

class Pipe:
    def __init__(self, length, width, height, padding):
        self.length = length
        self.width = width
        self.height = height
        self.padding = padding
        self.outer_solid = self.create_outer_solid()
        self.inner_void = self.create_inner_void()
        self.pipe = self.create_pipe()
        self.rotated_pipe = self.rotate_pipe()

    def create_outer_solid(self):
        return cq.Workplane("XY").rect(self.length, self.width).extrude(self.height)

    def create_inner_void(self):
        inner_length = self.length - 2 * self.padding
        inner_width = self.width - 2 * self.padding
        inner_height = self.height
        return cq.Workplane("XY").rect(inner_length, inner_width).extrude(inner_height)

    def create_pipe(self):
        return self.outer_solid - self.inner_void

    def rotate_pipe(self):
        return self.pipe.rotate(cq.Vector(1, 0, 0), cq.Vector(0, 0, 0), angleDegrees=90)

    def val(self):
        return self.rotated_pipe

# Create the pipe and export it as an STL file.
def create_pipe():
    length = 0.1875
    width = 0.1875
    height = 0.75
    padding = 0.014063
    pipe = Pipe(length, width, height, padding)
    return pipe

result = create_pipe().val()
result.val().exportStl("Const.stl")
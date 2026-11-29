from cadquery import cq

class MySketch:
    def __init__(self):
        self.sketch = cq.Sketch()
        self.cq_object = None

    def rect(self, width, height, mode='a', center=(0, 0)):
        if mode == 'a':
            self.sketch = self.sketch.rect(width, height)
        else:
            self.sketch = self.sketch.rect(width, height)

    def extrude(self, depth):
        self.cq_object = self.sketch.extrude(depth)
        return self

    def val(self):
        return self.cq_object

def create_3d_object():
    # Create a new CadQuery object
    obj = MySketch()

    # Define the dimensions
    length = 0.75
    height = 0.0018
    square_side_length = 0.021
    smaller_square_side_length = 0.0192
    depth = 0.84

    # Sketch a thin rectangle
    obj.rect(length, height)

    # Sketch a square on top of the rectangle
    obj.rect(square_side_length, square_side_length, mode='a')

    # Sketch another square above the first square
    obj.rect(smaller_square_side_length, smaller_square_side_length, mode='a')

    # Create a CadQuery object from the sketch and extrude it to create the 3D object
    obj = obj.extrude(depth)

    # Return the 3D object
    return obj

# Create the 3D object and export it to STL
result = create_3d_object()
result.val().exportStl("CoT_RS.stl")
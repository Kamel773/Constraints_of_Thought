from cadquery import cq

def create_square(length, side_length):
    # Create a square base with side length
    square = cq.Workplane("XY").rect(side_length, side_length)
    # Extrude the square base to a length
    extrude = square.extrude(length)
    return extrude

# Define parameters
side_length = 0.25
length = 0.5

# Create the 3D object
object = create_square(length, side_length)

# Export the object as STL
object.val().exportStl("Const.stl")
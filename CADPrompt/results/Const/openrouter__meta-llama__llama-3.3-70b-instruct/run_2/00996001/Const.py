# Import the necessary library
from cadquery import cq

# Define the width of the horizontal section of the U-shaped sketch.
width_horizontal = 0.083333

# Calculate the width of the upright columns based on the horizontal section width.
width_upright = 2 * width_horizontal

# Create a U-shaped sketch with the calculated dimensions.
def U_shape(width_horizontal, width_upright):
    # Create a new CadQuery object
    s = cq.Workplane('XY').rect(width_horizontal, width_upright).extrude(0.1)
    s2 = cq.Workplane('XY').rect(width_upright, width_horizontal).extrude(0.1)
    s3 = cq.Workplane('XY').rect(width_horizontal, width_upright).extrude(0.1)
    # Combine the three rectangles to form a U-shape
    shape = s.union(s2.translate((0, width_upright, 0))).union(s3.translate((width_horizontal, 0, 0)))
    return shape

# Extrude the U-shaped sketch to form the inverted table object.
def extrude(shape, height):
    return shape.extrude(height)

# Define the diameter of the circular hole.
diameter_hole = 0.1375

# Create a circular hole at the center of the horizontal surface.
def hole(shape, diameter, centered):
    # Create a new CadQuery object for the hole
    h = cq.Workplane('XY').circle(diameter/2).extrude(0.5)
    if centered:
        return shape.cut(h.translate((0, 0, 0)))
    else:
        return shape.cut(h)

# Create the U-shaped sketch and extrude it
result = U_shape(width_horizontal, width_upright)
result = extrude(result, 0.475)

# Create the circular hole
result = hole(result, diameter_hole, True)

# Export the result as an STL file
result.val().exportStl('Const.stl')
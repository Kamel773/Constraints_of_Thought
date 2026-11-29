from cadquery import cq

# Create a rectangular sketch with specified dimensions.
def create_rectangle(length, width):
    rect = cq.Workplane("XY").rect(length, width)
    return rect

# Extrude the rectangular sketch to a specified height.
def extrude_rectangle(rect, height):
    extruded_rect = rect.extrude(height)
    return extruded_rect

# Add a circular hole at the center of the rectangle.
def add_hole(rect, diameter):
    hole = cq.Workplane("XY").circle(diameter/2).extrude(height)
    result = rect.cut(hole)
    return result

# Create the rectangular object.
length = 0.75
width = 0.4
height = 0.2375
diameter = 0.11875

rect = create_rectangle(length, width)
extuded_rect = extrude_rectangle(rect, height)
result = add_hole(extuded_rect, diameter)

# Export the result as an STL file.
result.val().exportStl("Const.stl")
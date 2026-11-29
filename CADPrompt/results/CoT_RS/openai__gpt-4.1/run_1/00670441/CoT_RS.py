import cadquery as cq
import math

# Step 1: Calculate the circumradius of the regular octagon given side length
def octagon_circumradius(side):
    # For a regular n-gon, R = s / (2 * sin(pi/n))
    n = 8
    return side / (2 * math.sin(math.pi / n))

side_length = 1.00328
height = 0.271665
angle_z = 22.4
angle_x = -90
translate_vec = (-0.176576, 0, 0.286546)

R = octagon_circumradius(side_length)

# Step 2: Create a regular octagon polygon and extrude
result = (
    cq.Workplane("XY")
    .polygon(8, 2 * R)
    .extrude(height)
    .rotate((0,0,0), (0,0,1), angle_z)
    .rotate((0,0,0), (1,0,0), angle_x)
    .translate(translate_vec)
)

# Step 3: Export as STL
result.val().exportStl("CoT_RS.stl")
import cadquery as cq
import math

# Step 1: Draw the main rectangle
length = 0.5
width = 0.433013
thickness = 0.125
triangle_cut = 0.0625  # Size of right-angle triangle to cut from each corner

# Create the base rectangle (create a solid by extruding the rectangle first)
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(thickness)
)

# Step 2: Cut right triangles from each corner to form an octagon
# Define corner positions
corners = [
    ( length/2,  width/2),  # Top Right
    ( length/2, -width/2),  # Bottom Right
    (-length/2,  width/2),  # Top Left
    (-length/2, -width/2),  # Bottom Left
]

# Cut triangular prisms from the top face corners
for x_sign, y_sign in [(1,1), (1,-1), (-1,1), (-1,-1)]:
    corner_x = x_sign * length/2
    corner_y = y_sign * width/2
    # Define the triangular prism profile and extrude it through the main body
    tri = (
        cq.Workplane('XY')
        .moveTo(corner_x, corner_y)
        .lineTo(corner_x - x_sign*triangle_cut, corner_y)
        .lineTo(corner_x, corner_y - y_sign*triangle_cut)
        .close()
        .extrude(thickness + 0.001)  # Slight over-extrude to ensure clean cut
    )
    result = result.cut(tri)

# Step 3: Draw two large regular hexagons on opposite ends
hex_diam = length  # 0.5 units
hex_height = 0.75

def hex_center_pos(y_sign):
    # Place hexagon centered at y = ±width/2
    return (0, y_sign*(width/2))

for y_sign in [1, -1]:
    pos = hex_center_pos(y_sign)
    hexagon = (
        cq.Workplane('XY')
        .workplane(offset=thickness)
        .moveTo(pos[0], pos[1])
        .polygon(6, hex_diam)
        .extrude(hex_height)
    )
    result = result.union(hexagon)

# Export to STL
result.val().exportStl("CoT.stl")

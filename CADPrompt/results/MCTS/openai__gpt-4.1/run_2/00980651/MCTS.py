import cadquery as cq
import math

# Step 1: Sketch a regular hexagon with 6 sides, each measuring 1.47802 units in length.
# The circumscribed radius r = side / (2*sin(pi/6)) = side
side_length = 1.47802
num_sides = 6
hex_radius = side_length / (2 * math.sin(math.pi / num_sides))

# Create the hexagonal prism
hexagon = (
    cq.Workplane("XY")
    .polygon(nSides=num_sides, diameter=2*hex_radius)
    .extrude(0.5)
)

# Step 3: Sketch a circle with a diameter of 1.2 units centered on the top face of the extruded hexagon.
cyl_diameter = 1.2
cyl_height = 0.25  # half the hexagon's height

# Add the cylinder on top of the hexagon
result = (
    hexagon
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(cyl_diameter/2)
    .extrude(cyl_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")
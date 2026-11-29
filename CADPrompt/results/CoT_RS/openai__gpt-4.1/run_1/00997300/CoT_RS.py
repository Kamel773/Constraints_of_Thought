import cadquery as cq
import math

# Parameters
diameter_cylinder = 1.5
height_cylinder = 0.375

diameter_center_hole = 0.1875
diameter_small_hole = 0.1125
offset_small_hole = 0.24375

# Create main cylinder
result = cq.Workplane("XY").circle(diameter_cylinder/2).extrude(height_cylinder)

# Drill central hole
result = result.faces("<Z").workplane() \
    .hole(diameter_center_hole, height_cylinder)

# Drill three small holes in a triangular pattern
for i in range(3):
    angle = i * 120  # degrees
    x = offset_small_hole * math.cos(math.radians(angle))
    y = offset_small_hole * math.sin(math.radians(angle))
    result = result.faces("<Z").workplane() \
        .center(x, y) \
        .hole(diameter_small_hole, height_cylinder)

# Export to STL
result.val().exportStl("CoT_RS.stl")

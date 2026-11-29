from cadquery import cq
import numpy as np

# Step 1: Create a large cylinder with specified dimensions
cylinder_height = 0.375
cylinder_diameter = 1.5
cylinder = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)

# Step 2: Create a central hole through the cylinder
hole_diameter = 0.1875
central_hole = cq.Workplane("XY").circle(hole_diameter / 2).extrude(cylinder_height)

# Step 3: Define the arrangement of smaller holes around the central hole
num_smaller_holes = 3
smaller_hole_diameter = 0.1125
smaller_hole_offset = 0.24375

# Step 4: Position the smaller holes in a triangular formation
smaller_holes = []
for i in range(num_smaller_holes):
    angle = i * 120  # 120 degrees for an equilateral triangle
    x = smaller_hole_offset * np.cos(np.radians(angle))
    y = smaller_hole_offset * np.sin(np.radians(angle))
    smaller_hole = (cq.Workplane("XY")
                    .moveTo(x, y)
                    .circle(smaller_hole_diameter / 2)
                    .extrude(cylinder_height))
    smaller_holes.append(smaller_hole)

# Step 5: Combine the cylinder and holes using Boolean operations
result = (cylinder - central_hole - smaller_holes[0] - smaller_holes[1] - smaller_holes[2])
result.val().exportStl("Const.stl")
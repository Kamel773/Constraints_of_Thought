import cadquery as cq
import math

# Step 1: Create the main cylinder
main_cyl = cq.Workplane("XY").circle(1.5/2).extrude(0.375)

# Step 2: Create the central hole
main_cyl = main_cyl.faces("<Z").workplane().hole(0.1875)

# Step 3: Add three smaller holes in a triangular pattern
num_holes = 3
hole_diameter = 0.1125
hole_radius = 0.24375
for i in range(num_holes):
    angle_deg = 120 * i  # 0, 120, 240 degrees
    angle_rad = math.radians(angle_deg)
    x = hole_radius * math.cos(angle_rad)
    y = hole_radius * math.sin(angle_rad)
    main_cyl = main_cyl.faces("<Z").workplane().pushPoints([(x, y)]).hole(hole_diameter)

# Export as STL
main_cyl.val().exportStl("CoT.stl")
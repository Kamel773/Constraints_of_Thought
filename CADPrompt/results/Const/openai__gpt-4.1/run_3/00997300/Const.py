import cadquery as cq
import math

# Parameters
main_diameter = 1.5
main_height = 0.375
center_hole_diameter = 0.1875
small_hole_diameter = 0.1125
small_hole_offset = 0.24375
num_small_holes = 3

# Step 1: Create the main body cylinder
result = (
    cq.Workplane("XY")
    .circle(main_diameter / 2)
    .extrude(main_height)
)

# Step 2: Add the central through-hole
result = (
    result
    .faces("<Z")  # Select bottom face
    .workplane()
    .hole(center_hole_diameter)
)

# Step 3: Add three smaller holes in triangular formation
angles_deg = [i * 120 for i in range(num_small_holes)]
for angle_deg in angles_deg:
    angle_rad = math.radians(angle_deg)
    x = small_hole_offset * math.cos(angle_rad)
    y = small_hole_offset * math.sin(angle_rad)
    result = (
        result
        .faces("<Z")  # Select bottom face
        .workplane()
        .pushPoints([(x, y)])
        .hole(small_hole_diameter)
    )

# Export as STL
result.val().exportStl("Const.stl")
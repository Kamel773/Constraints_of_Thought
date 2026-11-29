import cadquery as cq

# Parameters
length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
hole_radius = hole_diameter / 2
hole_spacing = 0.195652
first_hole_x = 0.433378
num_holes = 3

# Calculate positions for the three holes along the length
hole_centers_x = [first_hole_x + i * hole_spacing for i in range(num_holes)]
hole_center_y = width / 2
hole_center_z = height / 2

# Create main block (centered at (0,0,0) by default, so we shift to place (0,0,0) at one corner)
block = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(False, False, False))
)

# Drill the three holes - all parallel to Z (height), through all
result = block
for x in hole_centers_x:
    result = (
        result.faces(">Z")
        .workplane(origin=(x, hole_center_y, height))
        .hole(hole_diameter, depth=height, clean=True)
    )

# Export to STL
result.val().exportStl("Const.stl")
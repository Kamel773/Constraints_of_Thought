import cadquery as cq

# Main cylinder parameters
main_diam = 1.5
main_radius = main_diam / 2
main_height = 0.1

# Hole parameters
hole_diam = 0.1124
hole_radius = hole_diam / 2
padding = 0.041187

# Calculate offset for hole centers from main center
offset = (main_radius - hole_radius - padding)

# Positions of holes in square layout
hole_positions = [
    ( offset,  offset),
    ( offset, -offset),
    (-offset,  offset),
    (-offset, -offset)
]

# Create main cylinder
result = cq.Workplane("XY").circle(main_radius).extrude(main_height)

# Drill holes
for x, y in hole_positions:
    result = result.faces("<Z").workplane().pushPoints([(x, y)]).hole(hole_diam, main_height + 0.01)  # slightly longer to ensure through-holes

# Rotate the square of holes by 45 degrees about Z axis (diagonal alignment)
result = result.rotate((0, 0, 0), (0, 0, 1), 45)

# Rotate the part 90 deg around Y axis
result = result.rotate((0, 0, 0), (0, 1, 0), 90)

# Center the part in 3D space: after rotation, the cylinder's axis is along X; shift so center is at (0,0,0)
# After rotation, the length along X is main_height, along Z is main_diam, so shift by -main_height/2 along X and -main_radius along Z
offset_x = -main_height/2
offset_z = -main_radius
result = result.translate((offset_x, 0, offset_z))

# Export as STL
result.val().exportStl("ToT.stl")
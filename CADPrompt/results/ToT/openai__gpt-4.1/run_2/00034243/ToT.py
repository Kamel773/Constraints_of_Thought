import cadquery as cq

# Parameters
main_diameter = 1.5
main_height = 0.1
hole_diameter = 0.1124
hole_radius = hole_diameter / 2
padding = 0.041187

# Calculate offsets
main_radius = main_diameter / 2
offset = main_radius - hole_radius - padding

# Hole positions (square layout, before rotation)
hole_positions = [
    ( offset,  offset),
    (-offset,  offset),
    (-offset, -offset),
    ( offset, -offset)
]

# Create main cylinder
part = cq.Workplane("XY").circle(main_radius).extrude(main_height)

# Add holes
for x, y in hole_positions:
    part = part.faces('>Z').workplane().pushPoints([(x, y)]).hole(hole_diameter, main_height + 0.01)

# Rotate the entire part by 45 deg around Z to align holes diagonally
part = part.rotate((0,0,0), (0,0,1), 45)

# Rotate 90 deg around Y axis
part = part.rotate((0,0,0), (0,1,0), 90)

# Center the part in 3D space: after rotation, main cylinder axis is along X,
# so translate so center is at (0, 0, 0)
# The cylinder is now from x=0 to x=main_height, so shift by -main_height/2 in X
part = part.translate((-main_height/2, 0, 0))

# Export to STL
part.val().exportStl("ToT.stl")
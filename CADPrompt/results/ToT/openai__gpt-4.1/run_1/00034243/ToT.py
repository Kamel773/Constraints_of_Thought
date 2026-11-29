import cadquery as cq

# Parameters
main_diameter = 1.5
main_radius = main_diameter / 2
main_height = 0.1
hole_diameter = 0.1124
hole_radius = hole_diameter / 2
padding = 0.041187

# Offset calculation for square layout
hole_offset = main_radius - hole_radius - padding

# Create main cylinder
part = cq.Workplane('XY').circle(main_radius).extrude(main_height)

# Define hole positions (square centered at origin, before rotation)
hole_positions = [
    ( hole_offset,  hole_offset),
    ( hole_offset, -hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset)
]

# Cut holes
for x, y in hole_positions:
    part = part.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(x, y)]).hole(hole_diameter)

# Rotate the part by 45 degrees around Z to align holes diagonally
part = part.rotate((0,0,0), (0,0,1), 45)

# Rotate the part by 90 degrees around Y to align as specified
part = part.rotate((0,0,0), (0,1,0), 90)

# Move so the part is centered properly in 3D space
# After Y rotation, main cylinder's axis is along X, so translate along X by -main_height/2
offset_x = -main_height / 2
part = part.translate((offset_x, 0, 0))

# Export STL
part.val().exportStl("ToT.stl")
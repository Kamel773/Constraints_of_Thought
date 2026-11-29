import cadquery as cq

# Parameters
main_diameter = 1.5
main_radius = main_diameter / 2
main_height = 0.1
hole_diameter = 0.1124
hole_radius = hole_diameter / 2
padding = 0.041187

# Calculate offset for holes (from center along X and Y)
hole_offset = (main_radius - hole_radius - padding)

# Base cylinder
part = cq.Workplane("XY").circle(main_radius).extrude(main_height)

# Hole positions (square, symmetric, before rotation)
hole_positions = [
    ( hole_offset,  hole_offset),
    ( hole_offset, -hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset)
]

# Cut holes
for x, y in hole_positions:
    part = part.faces("<Z").workplane().pushPoints([(x, y)]).hole(hole_diameter, main_height + 0.02)

# Rotate square of holes by 45 degrees around the Z axis
def rotate_about_center(obj, angle_deg):
    return obj.rotate((0,0,0), (0,0,1), angle_deg)
part = rotate_about_center(part, 45)

# Rotate entire part 90 degrees around Y axis
part = part.rotate((0,0,0), (0,1,0), 90)

# Move so that it's centered in 3D space (centered on XY, base at Z=0)
# After rotation, the cylinder axis is along X, so shift along X by -main_height/2
offset = -main_height/2
part = part.translate((offset, 0, 0))

# Export
part.val().exportStl("CoT_RS.stl")

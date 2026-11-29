import cadquery as cq

# Parameters
d_main = 1.5  # Main cylinder diameter
h_main = 0.1  # Main cylinder height
d_hole = 0.1124  # Hole diameter
padding = 0.041187

# Calculate offsets
main_radius = d_main / 2
hole_radius = d_hole / 2
offset = main_radius - hole_radius - padding

# Square positions (before rotation)
positions = [
    ( offset,  offset),
    ( offset, -offset),
    (-offset,  offset),
    (-offset, -offset)
]

# Create main cylinder
part = cq.Workplane("XY").circle(main_radius).extrude(h_main)

# Drill holes
for (x, y) in positions:
    part = part.faces("<Z").workplane().pushPoints([(x, y)]).hole(d_hole)

# Rotate square of holes 45 deg about Z
part = part.rotate((0, 0, 0), (0, 0, 1), 45)

# Rotate whole object 90 deg about Y
total_rot = part.rotate((0, 0, 0), (0, 1, 0), 90)

# Center the part in 3D space:
# After Y-rotation, the cylinder's axis is along X, so shift -h_main/2 along X
total_rot = total_rot.translate((-h_main/2, 0, 0))

# Export as STL
total_rot.val().exportStl("CoT.stl")
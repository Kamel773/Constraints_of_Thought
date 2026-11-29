import cadquery as cq

# Dimensions
length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
hole_spacing = 0.195652
num_holes = 3
first_hole_offset = 0.433378

# Create the base box
box = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))

# Y coordinate (width) center
hole_y = 0

# X coordinate: all holes on one side (let's pick the -X side), offset from left edge
x_left_edge = -length/2
hole_x = x_left_edge + first_hole_offset

# Z coordinates: center holes along the height, spaced by hole_spacing
# Let's center the triple of holes vertically
center_z = 0
hole_positions_z = [center_z + (i - 1) * hole_spacing for i in range(num_holes)]

# Drill the holes
part = box
for z in hole_positions_z:
    part = part.faces('>Y').workplane(centerOption='CenterOfMass') \
        .pushPoints([(hole_x, z)]) \
        .hole(hole_diameter)

# Export STL
part.val().exportStl("ToT.stl")
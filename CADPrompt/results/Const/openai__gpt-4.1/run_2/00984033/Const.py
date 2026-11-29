import cadquery as cq

# Step 1: Define plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Step 2: Hole diameter
hole_diameter = 0.301003
hole_radius = hole_diameter / 2

# For placing holes, compute half-length and half-width for plate centering
half_length = length / 2
half_width = width / 2
half_height = height / 2

# Step 3: First hole center position (relative to plate center)
hole_offset_x1 = -half_length + 0.446488
hole_offset_y = +half_height - 0.050167

# Step 5: Hole spacing
dx = hole_diameter + 0.050167
hole_offset_x2 = hole_offset_x1 + dx
hole_offset_x3 = hole_offset_x2 + dx

# All holes are on top face (Z = +half_width), so sketch on XY plane at top face
# Step 1: Create the plate
plate = (
    cq.Workplane("XY")
    .box(length, height, width, centered=(True, True, True))
)

# Step 6: Cut the three holes
# Holes in CQ are made by sketching on face and using .cutThruAll()
result = (
    plate
    .faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints([
        (hole_offset_x1, hole_offset_y),
        (hole_offset_x2, hole_offset_y),
        (hole_offset_x3, hole_offset_y)
    ])
    .hole(hole_diameter)
)

# Step 7: Rotate part 180 degrees around Z axis
result = result.rotate((0, 0, 0), (0, 0, 1), 180)

# Export as STL
result.val().exportStl("Const.stl")
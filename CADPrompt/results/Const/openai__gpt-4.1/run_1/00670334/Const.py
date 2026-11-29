import cadquery as cq

# Parameters
length = 0.75  # X direction
width = 0.4    # Y direction
height = 0.2375  # Z direction
hole_diameter = 0.11875
hole_depth = height  # Through all

# Step 1 & 2: Create base rectangle and extrude
solid = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 3 & 4: Locate center of top face and add circular hole
solid = (
    solid
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter, depth=hole_depth)
)

# Export as STL
solid.val().exportStl("Const.stl")
import cadquery as cq

# Step 1: Draw a square sketch as the base profile
length = 1.5
width = 1.5
square_profile = cq.Workplane("XY").rect(length, width)

# Step 2: Extrude the square to specified thickness
extrude_height = 0.1125
solid = square_profile.extrude(extrude_height)

# Step 3: Locate the center of the top face
# Step 4: Create a circular hole at the center
hole_diameter = 0.15
hole_depth = extrude_height  # through hole
solid_with_hole = (
    solid.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter, depth=hole_depth)
)

# Export as STL
solid_with_hole.val().exportStl("Const.stl")
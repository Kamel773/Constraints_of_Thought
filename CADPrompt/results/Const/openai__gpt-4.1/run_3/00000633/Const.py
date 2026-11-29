import cadquery as cq

# Dimensions
length = 0.75
width = 0.1875
height = 0.00391
hole_diameter = 0.12512

# Step 1: Create the rectangular block
block = cq.Workplane("XY").box(length, width, height)

# Step 2 & 3: Locate the center of the top face and create a hole at center
# In CadQuery, a hole at the center of the top face can be made by: move to the top, then hole()
block_with_hole = (
    block
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter)
)

# Export the result as STL
block_with_hole.val().exportStl("Const.stl")
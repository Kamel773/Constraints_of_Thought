import cadquery as cq

# Dimensions (all units are assumed consistent)
length = 1.09115
width = 1.5
block_height = 0.361568
cyl_diameter = 0.427203
cyl_height = 0.271176

# Step 1 & 2: Create the base rectangular block
block = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(block_height)
)

# Step 3 & 4: On top face, sketch centered circle
# The center of the top face in CadQuery is (0,0) if the block is centered
cylinder = (
    block.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Resulting solid
result = cylinder

# Export as STL
result.val().exportStl("Const.stl")
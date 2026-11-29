import cadquery as cq

# Define dimensions
length = 1.09115
width = 1.5
block_height = 0.361568
cyl_diameter = 0.427203
cyl_radius = cyl_diameter / 2
cyl_height = 0.271176

# Step 1 & 2: Create the rectangular block
block = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(block_height)
)

# Step 3: Select the top face for the cylinder
# The top face is parallel to the XY plane and farthest in +Z
top_face = block.faces("+Z").workplane(centerOption="CenterOfBoundBox")

# Step 4 & 5: Sketch and extrude the cylinder on the top face
result = (
    top_face
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Merge the cylinder with the block
final = block.union(result)

# Export the result as STL
final.val().exportStl("Const.stl")
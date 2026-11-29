import cadquery as cq

# Parameters
length = 1.09115
width = 1.5
block_height = 0.361568
cyl_diameter = 0.427203
cyl_height = 0.271176

# Step 1 & 2: Create the base block
block = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(block_height)
)

# Step 3: Select the top face for cylinder placement
# The top face is the face with the largest Z value

top_face = block.faces("+Z").workplane(centerOption="CenterOfBoundBox")

# Step 4 & 5: Draw and extrude the cylinder on the top face
result = (
    top_face
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# The result variable now holds the combined solid
# Export the solid to STL
result.val().exportStl("Const.stl")
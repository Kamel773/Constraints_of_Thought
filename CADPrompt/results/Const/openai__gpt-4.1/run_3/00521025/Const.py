import cadquery as cq

# Step 1: Define main prism dimensions
length = 1.0
width = 0.1
height = 1.25

# Step 2: Slightly extrude the prism for added thickness
extrude_distance = 0.05

# Create the main prism and extrude upward
prism = (
    cq.Workplane('XY')
    .box(length, width, height)
    .faces('>Z')
    .workplane()
    .rect(length, width)
    .extrude(extrude_distance)
)

# Now, the total height of the prism is:
total_height = height + extrude_distance

# Step 3: Define hole dimensions
hole_length = 0.5
hole_width = 0.1  # Matches the prism width
hole_height = 0.075

# Step 4 & 5: Position the hole
# The hole must be horizontally centered, and its bottom is 0.25 units above the prism base
hole_center_z = -total_height / 2 + 0.25 + hole_height / 2

hole = (
    cq.Workplane('XY')
    .center(0, 0)
    .workplane(offset=hole_center_z)
    .box(hole_length, hole_width, hole_height, centered=(True, True, True))
)

# Step 6: Subtract the hole from the prism
result = prism.cut(hole)

# Step 7: Translate the entire object for better visualization
final = result.translate((0.1, 0.1, 0.1))

# Export as STL
final.val().exportStl("Const.stl")
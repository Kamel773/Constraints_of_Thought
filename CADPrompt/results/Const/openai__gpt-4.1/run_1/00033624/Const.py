import cadquery as cq

# Step 1: Define dimensions
length = 0.21429
width = 0.75
height = 0.21429

# Step 3: Hole diameter
hole_diameter = 0.05371

# Step 4: Calculate hole offset from center (along X)
hole_padding = 0.048699
hole_x_offset = (length / 2) - hole_padding

# Step 5: Hole centers (on top face, centered in Y)
hole_centers = [(-hole_x_offset, 0), (hole_x_offset, 0)]

# Step 2: Create the box (centered at origin)
block = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Step 6: Cut holes from the top face, through the entire height
block = (
    block.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints(hole_centers)
    .hole(hole_diameter, height)
)

# Export as STL
block.val().exportStl("Const.stl")
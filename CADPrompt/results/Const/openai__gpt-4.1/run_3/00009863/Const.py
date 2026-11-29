import cadquery as cq

# Step 1: Define the dimensions
length = 1.5
width = 0.83721
height = 0.07849

# Step 2: Create the rectangular prism (box)
# Step 3: Position the base centered on XY at the origin (so Z=0 is at the base)
# In CadQuery, the default box is centered at the origin, so to have the base at Z=0, move it up by height/2
box = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Export as STL
box.val().exportStl("Const.stl")
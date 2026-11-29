import cadquery as cq

# Step 1: Define dimensions for the rectangular block
length = 0.75
width = 0.1875
height = 0.00391

# Step 3: Define hole diameter
hole_diameter = 0.12512

# Step 1: Create the rectangular block
block = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Step 2: The center of the block is at (0, 0) in XY, bottom face at Z=0
hole_center_x = 0
hole_center_y = 0
hole_center_z = height / 2

# Step 3: Create a hole at the center
block_with_hole = (
    block
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter)
)

# Step 4: The final object is the block with the hole subtracted
result = block_with_hole

# Export to STL
result.val().exportStl("Const.stl")
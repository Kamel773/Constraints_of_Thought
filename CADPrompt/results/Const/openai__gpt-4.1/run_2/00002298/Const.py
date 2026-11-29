import cadquery as cq

# Step 1: Define main prism dimensions
length = 0.75
width = 0.28043
height = 0.02045

# Step 2: Define cut-out dimensions (same height as prism)
cutout_length = 0.318403
cutout_width = 0.157741
cutout_height = height

# Step 3: Build the main rectangular prism, centered at (0,0,0)
prism = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Step 4: Calculate cut-out center position
# Centered along length (X), offset in width (Y), centered in height (Z)
cutout_center_x = 0.0
cutout_center_y = 0.021963
cutout_center_z = 0.0

# Step 5: Create the cut-out shape at the correct position
cutout = (
    cq.Workplane("XY")
    .center(cutout_center_x, cutout_center_y)
    .box(cutout_length, cutout_width, cutout_height, centered=(True, True, True))
)

# Step 6: Subtract cut-out from main prism
result = prism.cut(cutout)

# Step 7: Rotate the part by -90 degrees about the X axis
result = result.rotate((0,0,0), (1,0,0), -90)

# Step 8: Center the part at the origin
# Use OCC shape's CenterOfMass method instead of Compound
com = cq.Shape.centerOfMass(result.val())
result = result.translate((-com.x, -com.y, -com.z))

# Export as STL
result.val().exportStl("Const.stl")
import cadquery as cq

# Parameters
length = 0.75    # overall bounding rectangle length (X)
width = 0.75     # overall bounding rectangle width (Y)
height = 0.1875  # extrusion height (Z)

# The inner square to cut out to form the 'L' shape
cutout_size = 0.375  # size of the removed square

# 1. Start with the outer rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# 2. Remove the square cutout from one corner
# We'll cut from the top right corner (positive X, positive Y)
# Calculate the center of the cutout square relative to the part's center
cutout_center_x = (length - cutout_size) / 2
cutout_center_y = (width - cutout_size) / 2

cutout = (
    cq.Workplane("XY")
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_size, cutout_size)
    .extrude(height + 0.01)  # extrude just a bit more to ensure full cut
)

# 3. Cut the square from the main solid
L_shape = result.cut(cutout)

# 4. Export the solid
L_shape.val().exportStl("Const.stl")
import cadquery as cq

# Step 1: Define main rectangle dimensions
rect_width = 0.75
rect_height = 0.5

# Step 2: Define square cutout size
square_side = 0.25

# Step 3: Calculate center positions
# The rectangle is centered at (0,0) by default in cadquery's workplane
# Top edge of rectangle: y = rect_height / 2
# Center of top edge: x = 0
# The square's top edge should be at y = rect_height / 2
# The square's center y is thus (rect_height / 2) - (square_side / 2)
cutout_center_y = (rect_height / 2) - (square_side / 2)
cutout_center_x = 0  # centered horizontally

# Step 4: Create the rectangle and immediately extrude into a solid
extrude_depth = 0.25
profile = (
    cq.Workplane("XY")
    .rect(rect_width, rect_height)
    .extrude(extrude_depth)
)

# Step 5: Create the square cutout as a solid
cutout = (
    cq.Workplane("XY")
    .center(cutout_center_x, cutout_center_y)
    .rect(square_side, square_side)
    .extrude(extrude_depth)
)

# Step 6: Subtract the cutout from the main solid
solid = profile.cut(cutout)

# Export as STL
solid.val().exportStl("Const.stl")
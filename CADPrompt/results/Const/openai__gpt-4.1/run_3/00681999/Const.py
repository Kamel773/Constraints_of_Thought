import cadquery as cq

# Step 1: Define main rectangle dimensions
rect_width = 0.75
rect_height = 0.5

# Step 2: Define square cutout size
square_side = 0.25

# Step 3: Calculate positions
# Rectangle center is at (0, 0) in CadQuery's default plane
# Rectangle top edge is at y = rect_height / 2
# Square top edge must align with rectangle top edge, and square center.x == 0
square_center_x = 0.0
square_top_y = rect_height / 2
# Square bottom y should be at 0 (rectangle center)
square_bottom_y = 0.0
# so center y of square is halfway between top and bottom
def midpoint(a, b):
    return 0.5 * (a + b)
square_center_y = midpoint(square_top_y, square_bottom_y)

# Step 4: Build the rectangle and extrude it
# Step 5: Cut the square from the rectangle after extrusion
profile = (
    cq.Workplane("XY")
    .rect(rect_width, rect_height)
    .extrude(0.25)
    .faces('>Z')
    .workplane()
    .center(square_center_x, square_center_y)
    .rect(square_side, square_side)
    .cutBlind(-0.26) # slightly more than the thickness to ensure full cut
)

# Export to STL
profile.val().exportStl("Const.stl")
import cadquery as cq

# Rectangle dimensions
rect_width = 0.75
rect_height = 0.5
extrude_depth = 0.25

# Square cutout dimensions
cutout_size = 0.25

# Calculate cutout position:
# The cutout's top edge aligns with the center of the top edge of the rectangle.
# In CQ's default orientation, the rectangle is centered at (0,0), so its top edge is at y = rect_height/2.
# The cutout should be centered horizontally (x = 0).
# The top edge of the cutout is at y = rect_height/2
# The bottom edge of the cutout is at y = rect_height/2 - cutout_size

# Starting with the base rectangle
result = (
    cq.Workplane("XY")
    .rect(rect_width, rect_height)
    .extrude(extrude_depth)
)

# Create the square cutout as a solid to subtract
cutout = (
    cq.Workplane("XY")
    .center(0, rect_height/2 - cutout_size/2)
    .rect(cutout_size, cutout_size)
    .extrude(extrude_depth + 0.01)  # Slightly over-extrude to ensure clean cut
)

# Subtract the cutout from the rectangle
final = result.cut(cutout)

# Export as STL
final.val().exportStl("ToT.stl")
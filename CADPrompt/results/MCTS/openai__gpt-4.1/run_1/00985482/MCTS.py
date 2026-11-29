import cadquery as cq

# Trapezoid parameters
bottom_length = 0.75
left_margin = 0.117823
right_margin = 0.16366
height = 0.340821
extrude_height = 0.031444
hole_offset = 0.047166

# Calculate top length of the outer trapezoid
outer_top_length = bottom_length - left_margin - right_margin

# Outer trapezoid corner points (2D, in XY plane)
# Place bottom edge centered at y=0, from (-bottom_length/2, 0) to (bottom_length/2, 0)
# Left and right margins define the offsets for the top edge
p1 = (-bottom_length/2, 0)  # Bottom left
p2 = (bottom_length/2, 0)   # Bottom right
p3 = (bottom_length/2 - right_margin, height)  # Top right
p4 = (-bottom_length/2 + left_margin, height)  # Top left
outer_pts = [p1, p2, p3, p4]

# Build outer solid
outer = (
    cq.Workplane("XY")
    .polyline(outer_pts)
    .close()
    .extrude(extrude_height)
)

# Calculate inner trapezoid points (offset inwards by hole_offset)
# Bottom edge
inner_p1 = (p1[0] + hole_offset, p1[1] + hole_offset)
inner_p2 = (p2[0] - hole_offset, p2[1] + hole_offset)
# Top edge
inner_p3 = (p3[0] - hole_offset, p3[1] - hole_offset)
inner_p4 = (p4[0] + hole_offset, p4[1] - hole_offset)
inner_pts = [inner_p1, inner_p2, inner_p3, inner_p4]

# Build and cut the inner trapezoidal hole (through all)
result = (
    outer
    .faces('>Z').workplane()
    .polyline(inner_pts)
    .close()
    .cutBlind(-extrude_height)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")
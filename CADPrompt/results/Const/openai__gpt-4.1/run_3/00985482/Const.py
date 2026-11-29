import cadquery as cq

# Step 1: Define base trapezoid's bottom edge (length)
bottom_length = 0.75

# Step 2: Set margins and compute top edge length
left_margin = 0.117823
right_margin = 0.16366
top_length = bottom_length - left_margin - right_margin

# Step 3: Define the height (width in sketch plane) of the trapezoid
trapezoid_height = 0.340821

# Step 4: Sketch the base trapezoid
# We'll sketch on the XY plane, with the bottom edge along Y=0 and centered at (0,0)
# Vertices: bottom left, bottom right, top right, top left
bl = (-bottom_length / 2, 0)
br = (bottom_length / 2, 0)
tl = (-top_length / 2, trapezoid_height)
tr = (top_length / 2, trapezoid_height)

base_trapezoid_wire = (
    cq.Workplane("XY")
    .polyline([bl, br, tr, tl, bl])
    .close()
)

# Step 5: Extrude the trapezoid profile to create the solid
extrude_height = 0.031444
solid = base_trapezoid_wire.extrude(extrude_height)

# Step 6: Create inner trapezoid (hole) offset from each edge
hole_offset = 0.047166
inner_bottom_length = bottom_length - 2 * hole_offset
inner_top_length = top_length - 2 * hole_offset
inner_trapezoid_height = trapezoid_height - 2 * hole_offset

# Step 7: Position inner trapezoid concentrically within the base
# The inner trapezoid is inset by hole_offset from each edge
# Its bottom edge should start at Y = hole_offset, and its top edge at Y = trapezoid_height - hole_offset
ibl = (-inner_bottom_length / 2, hole_offset)
ibr = (inner_bottom_length / 2, hole_offset)
itr = (inner_top_length / 2, trapezoid_height - hole_offset)
itl = (-inner_top_length / 2, trapezoid_height - hole_offset)

inner_trapezoid_wire = (
    cq.Workplane("XY")
    .polyline([ibl, ibr, itr, itl, ibl])
    .close()
)

# Step 8: Extrude the inner trapezoid as a cut through the solid
cut_depth = extrude_height
hole = inner_trapezoid_wire.extrude(cut_depth)
result = solid.cut(hole)

# Export the resulting solid
result.val().exportStl("Const.stl")
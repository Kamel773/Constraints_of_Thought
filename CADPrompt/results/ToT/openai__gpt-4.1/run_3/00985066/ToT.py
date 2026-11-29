import cadquery as cq

# Dimensions (all in meters)
col_length = 0.05      # column depth (thickness)
col_width = 0.35       # column width
col_height = 0.725     # column (leg) height
hor_length = 1.175     # horizontal section length
hor_width = 0.35       # horizontal section width
hor_height = 0.025     # horizontal (tabletop) height

# Calculate positions
# The 'table' is upside down: legs extend upwards from the horizontal section
# We'll build one column (leg), then the other, then the horizontal section connecting them

# The legs are on the outside edges of the horizontal piece
leg1 = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height)
    .translate((-(hor_length/2-col_length/2), 0, col_height/2))
)

leg2 = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height)
    .translate(((hor_length/2-col_length/2), 0, col_height/2))
)

# The horizontal section sits above the legs
horizontal = (
    cq.Workplane("XY")
    .box(hor_length, hor_width, hor_height)
    .translate((0, 0, col_height + hor_height/2))
)

# Combine into a single solid
result = leg1.union(leg2).union(horizontal)

# Export as STL
result.val().exportStl("ToT.stl")
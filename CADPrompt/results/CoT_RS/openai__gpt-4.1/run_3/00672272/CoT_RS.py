import cadquery as cq

# Dimensions
rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568
sq_width = rect_width
sq_length = rect_length / 16  # 0.040483
sq_height = rect_height / 3   # 0.008523

# Base rectangle
obj = (
    cq.Workplane("XY")
    .box(rect_length, rect_width, rect_height, centered=(True, True, False))
)

# Calculate positions for the small squares
# They are centered on the short (width) edges, flush with the main body's top face
x_offset = (rect_length / 2) - (sq_length / 2)
y_offset = 0
z_offset = rect_height  # Place on top

# Add first square on one end
obj = obj.union(
    cq.Workplane("XY")
    .transformed(offset=(x_offset, y_offset, z_offset))
    .box(sq_length, sq_width, sq_height, centered=(True, True, False))
)

# Add second square on the opposite end
obj = obj.union(
    cq.Workplane("XY")
    .transformed(offset=(-x_offset, y_offset, z_offset))
    .box(sq_length, sq_width, sq_height, centered=(True, True, False))
)

# Export to STL
obj.val().exportStl("CoT_RS.stl")

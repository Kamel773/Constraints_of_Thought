import cadquery as cq

# Rectangle dimensions
rect_width = 0.399631
rect_height = 0.091591
extrude_height = 0.133054

# Semi-hexagon dimensions
semi_hex_length = (2/3) * rect_width  # Along rectangle's long edge
semi_hex_width = 0.188808

# Start the base rectangle sketch centered at (0,0)
sketch = (
    cq.Workplane("XY")
    .center(-rect_width / 2, -rect_height / 2)
    .rect(rect_width, rect_height)
)

# Attach semi-hexagonal section at left edge (y = 0, x = -rect_width/2)
# The semi-hexagon will start at (x0, y0) = (-rect_width/2, -rect_height/2)
# and run along Y for semi_hex_length
x0 = -rect_width / 2
y0 = -rect_height / 2

# Define the points of the semi-hexagon (flat along rectangle, three points)
# The semi-hexagon will be attached along the rectangle's left edge and extend outwards
# The three points are:
# 1. Start at (x0, y0)
# 2. Go up along Y: (x0, y0 + semi_hex_length)
# 3. The semi-hexagon's arc is between these two, with max width semi_hex_width

# Construct the three vertices for the semi-hexagon (using 3 points and two angled edges)
# For a regular hexagon, each segment is 60deg, so for a semi-hexagon, we use 3 points:
# Left base, top left (60deg), top right (0deg), bottom right (-60deg), back to left base
p0 = (x0, y0)  # bottom-left of rectangle
p1 = (x0, y0 + semi_hex_length)  # top-left of rectangle (where semi-hexagon ends)
# The outer points (at max width) are centered along the semi-hexagon's run
center_y = y0 + semi_hex_length / 2
half_width = semi_hex_width / 2
p2 = (x0 - half_width, center_y)  # Outward point (widest)

# The semi-hexagon, as viewed from above, is three straight segments:
# From p0 up to p1 (along rectangle edge), then from p1 to p2 (outward), then from p2 back to p0 (outward)
# But for a more true semi-hexagon, we need to form a polyline with 4 points:
# p0 (start), p1 (top), p3 (outer top), p2 (outer bottom), back to p0
# Let's define:
p_top = (x0, y0 + semi_hex_length)  # Top of rectangle edge
p_bottom = (x0, y0)  # Bottom of rectangle edge
p_outer_top = (x0 - half_width, y0 + semi_hex_length * 0.75)  # Outward at 3/4
p_outer_bottom = (x0 - half_width, y0 + semi_hex_length * 0.25)  # Outward at 1/4

# Now, build the rectangle and semi-hexagon as a single wire
profile = (
    cq.Workplane("XY")
    .center(-rect_width / 2, -rect_height / 2)
    .moveTo(0, 0)
    # Rectangle
    .lineTo(rect_width, 0)
    .lineTo(rect_width, rect_height)
    .lineTo(0, rect_height)
    # Start semi-hexagon at top-left
    .lineTo(0, rect_height * 0.75 + semi_hex_length * 0.25)  # Align with semi-hex start
    .spline(
        [
            (0, rect_height * 0.75 + semi_hex_length * 0.25),
            (x0 - half_width, y0 + semi_hex_length * 0.75),  # outer top
            (x0 - half_width, y0 + semi_hex_length * 0.25),  # outer bottom
            (0, 0)
        ]
    )
    .close()
)

# Extrude
result = profile.extrude(extrude_height)

# Export as STL
result.val().exportStl("MCTS_with_CoT.stl")
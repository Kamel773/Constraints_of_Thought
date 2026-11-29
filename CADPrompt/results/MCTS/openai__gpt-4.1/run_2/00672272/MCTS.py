import cadquery as cq

# Dimensions
rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568

square_length = rect_length / 16  # 0.040483 units
square_width = rect_width         # 0.051136 units
square_height = rect_height/3     # 0.008523 units

# Create the main rectangle (base)
result = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Positions for the small squares: centered on the midpoints of the short edges
offset_x = (rect_length / 2) - (square_length / 2)
# Both squares are flush with the short (width) edges, centered along width
square_centers = [(-offset_x, 0), (offset_x, 0)]

# Add the two small squares
for x, y in square_centers:
    # Pick the single top face by area (since faces('+Z') may select multiple coplanar faces on a complex result)
    result = (
        result.faces('>Z')
        .workplane(centerOption="CenterOfMass")
        .center(x, y)
        .rect(square_length, square_width)
        .extrude(square_height)
    )

# Export as STL
result.val().exportStl("MCTS.stl")
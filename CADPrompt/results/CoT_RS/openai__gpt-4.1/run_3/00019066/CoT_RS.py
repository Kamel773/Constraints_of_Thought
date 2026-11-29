import cadquery as cq

# Dimensions
rect_length = 0.345     # main rectangle length
rect_width = 0.0024     # main rectangle width
rect_thickness = 0.002  # marginal extrusion thickness (assumed, since not specified)

# Rod dimensions
rod_width = 0.00375
rod_height = 0.75       # 3x the rectangle length
rod_depth = 0.0075

# Create the base rectangle
base = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_thickness)
)

# Position the rod at one corner (let's use the lower left, at (-(rect_length/2), -(rect_width/2)))
rod = (
    cq.Workplane("XY")
    .transformed(offset=(
        -(rect_length/2),
        -(rect_width/2),
        rect_thickness
    ))
    .box(rod_width, rod_depth, rod_height, combine=False)
)

# Combine base and rod
final = base.union(rod)

# Export as STL
final.val().exportStl("CoT_RS.stl")

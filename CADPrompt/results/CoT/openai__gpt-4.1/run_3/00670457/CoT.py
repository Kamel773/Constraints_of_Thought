import cadquery as cq

# Dimensions
rect_length = 0.120604  # along X
rect_width = 0.051687   # along Y
extrude_height = 0.75

# Trapezium dimensions
trapezium_base = rect_width  # base along Y
trapezium_top = 0.025       # arbitrary top edge shorter than base
trapezium_height = 0.03     # height of trapezium in +Y direction

# Draw the rectangle
rect = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(extrude_height)
)

# Coordinates for trapezium (attached to the top edge, Y+)
trapezium_points = [
    (-rect_length/2, rect_width/2, 0),  # left base
    (rect_length/2, rect_width/2, 0),   # right base
    (rect_length/2 - trapezium_top/2, rect_width/2 + trapezium_height, 0),  # right top
    (-rect_length/2 + trapezium_top/2, rect_width/2 + trapezium_height, 0), # left top
]

# Draw the trapezium
trapezium = (
    cq.Workplane("XY")
    .polyline([
        (trapezium_points[0][0], trapezium_points[0][1]),
        (trapezium_points[1][0], trapezium_points[1][1]),
        (trapezium_points[2][0], trapezium_points[2][1]),
        (trapezium_points[3][0], trapezium_points[3][1]),
        (trapezium_points[0][0], trapezium_points[0][1])
    ])
    .close()
    .extrude(extrude_height)
)

# Combine the rectangle and the trapezium using union
result = rect.union(trapezium)

# Save as STL
result.val().exportStl("CoT.stl")

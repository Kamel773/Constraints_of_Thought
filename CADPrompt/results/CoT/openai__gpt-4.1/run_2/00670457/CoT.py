import cadquery as cq

# Dimensions
rect_length = 0.120604  # long side of rectangle
rect_width = 0.051687   # short side of rectangle (also base of trapezium)
trapezium_base = rect_width
trapezium_top = 0.03  # arbitrary top length, can be changed as needed
trapezium_height = 0.025  # arbitrary height, can be changed as needed
extrude_height = 0.75

# Start a new workplane
result = cq.Workplane("XY")

# Draw the rectangle first
result = result.rect(rect_length, rect_width)

# Switch to construction geometry to find the edge for the trapezium
# We'll attach trapezium to the positive Y edge of the rectangle

# Move to the top edge (centered on Y)
trapezium_base_center = (0, rect_width / 2)

# Define the four points of the isosceles trapezium
# The base is attached to the rectangle's top edge
half_base = trapezium_base / 2
half_top = trapezium_top / 2
trapezium_pts = [
    ( -half_base, 0 ),  # left base
    (  half_base, 0 ),  # right base
    (  half_top, trapezium_height ),  # right top
    ( -half_top, trapezium_height )   # left top
]

# Move to the top edge, then draw the trapezium
result = result.moveTo(0, rect_width/2)
result = result.polyline(trapezium_pts).close()

# Extrude the combined profile
solid = result.extrude(extrude_height)

# Export to STL
solid.val().exportStl("CoT.stl")

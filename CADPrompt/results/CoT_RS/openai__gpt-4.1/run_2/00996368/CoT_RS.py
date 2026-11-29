import cadquery as cq

# Dimensions
total_width = 0.399631
rect_height = 0.091591
hex_section_length = (2/3) * total_width  # 0.26642066666666665
hex_max_width = 0.188808
extrude_depth = 0.133054

# Create the rectangular base
result = cq.Workplane("XY").rect(total_width, rect_height)

# Points for the semi-hexagonal section
# Attach to the bottom (long) edge, starting at left corner
x0 = -total_width/2  # leftmost x
x1 = x0 + hex_section_length  # end of hex section

y_bottom = -rect_height/2

y_hex_top = y_bottom + hex_max_width

# The semi-hexagon: 3 points from left to right, forming half a hexagon
# The points: left-bottom, left-top, middle-top, right-top, right-bottom
p0 = (x0, y_bottom)  # start at left-bottom
p1 = (x0, y_hex_top) # up to left-top
p2 = (x0 + hex_section_length/2, y_hex_top + (hex_section_length/2) * (3**0.5)/2) # middle-top
p3 = (x1, y_hex_top)
p4 = (x1, y_bottom)

# Now, combine the rectangle and the semi-hexagon
# We'll do this by starting a new workplane and sketching the combined outline
points = [
    (x0, rect_height/2),  # top-left corner of rectangle
    (x0 + total_width, rect_height/2),  # top-right
    (x0 + total_width, y_bottom),  # bottom-right
    (x1, y_bottom),  # start of hex section on bottom edge
    (x1, y_hex_top),  # up to right-top of hex section
    (x0 + hex_section_length/2, y_hex_top + (hex_section_length/2) * (3**0.5)/2), # hex apex
    (x0, y_hex_top),  # left-top of hex section
    (x0, y_bottom),  # back down to bottom-left of rectangle
]

# Close the polyline
outline = cq.Workplane("XY").polyline(points).close()

# Extrude
result = outline.extrude(extrude_depth)

# Export as STL
result.val().exportStl("CoT_RS.stl")

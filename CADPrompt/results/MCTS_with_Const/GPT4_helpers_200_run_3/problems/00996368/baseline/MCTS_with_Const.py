import cadquery as cq

# Rectangle parameters
rect_width = 0.399631
rect_height = 0.091591
extrude_height = 0.133054
hex_length = (2/3) * rect_width  # 2/3 of rectangle length
hex_max_width = 0.188808

# Start workplane
wp = cq.Workplane('XY')

# Draw rectangle, bottom left at (0,0)
wp = wp.moveTo(0, 0).lineTo(rect_width, 0).lineTo(rect_width, rect_height).lineTo(0, rect_height).close()

# Attach semi-hexagonal section to bottom long edge, starting at (0,0)
# The semi-hexagon will be a half-hexagon protruding down from the edge
# The half-hexagon will have 4 points (for 3 sides): (0,0), (L,0), (L/2, -W), (0,0)
# But to be more precise, we'll create 3 segments forming the half-hexagon:
# vertices: (0,0), (hex_length,0), (hex_length*3/4, -hex_max_width/2), (hex_length/2, -hex_max_width), (hex_length/4, -hex_max_width/2), (0,0)

# Move to (0,0)
wp = wp.moveTo(0, 0)
# Draw along the bottom edge of the rectangle to (hex_length,0)
wp = wp.lineTo(hex_length, 0)
# Three vertices of the semi-hexagon
wp = wp.lineTo(hex_length * 3/4, -hex_max_width/2)
wp = wp.lineTo(hex_length/2, -hex_max_width)
wp = wp.lineTo(hex_length/4, -hex_max_width/2)
# Return to (0,0)
wp = wp.close()

# Extrude the combined profile
result = wp.extrude(extrude_height)

# Export the final solid as STL
result.val().exportStl("MCTS_with_Const.stl")

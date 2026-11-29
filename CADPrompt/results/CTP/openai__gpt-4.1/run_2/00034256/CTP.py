import cadquery as cq

# Parameters
base_length = 0.75
u_width = 0.3
close_width = u_width + 0.45
base_height = 0.15
bracket_height = 0.45
wall_thickness = (base_length - u_width)/2

# Create the two side walls and the bottom (all as solids)
side1 = cq.Workplane('XY').center(-base_length/2 + wall_thickness/2, 0).rect(wall_thickness, u_width).extrude(base_height)
side2 = cq.Workplane('XY').center(base_length/2 - wall_thickness/2, 0).rect(wall_thickness, u_width).extrude(base_height)
bottom = cq.Workplane('XY').rect(base_length, wall_thickness).translate((0, -(u_width/2)+(wall_thickness/2), 0)).extrude(base_height)

# Union the U-bracket
u_bracket = side1.union(side2).union(bottom)

# Add the closing bar
closing_bar = cq.Workplane('XY').center(0, u_width/2 + wall_thickness/2).rect(close_width, wall_thickness).extrude(bracket_height-base_height).translate((0, 0, base_height))

# Final bracket
result = u_bracket.union(closing_bar)

result.val().exportStl('CTP.stl')
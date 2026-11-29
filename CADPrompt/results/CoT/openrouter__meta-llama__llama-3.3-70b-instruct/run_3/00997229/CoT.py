from cadquery import cq

# Create a sketch of a long rectangle with a length of 0.848067 units and a width of 0.197368 units
rect = cq.Workplane('XY').rect(0.848067, 0.197368)

# Replace the ends of the rectangle with two circles
circle1 = cq.Workplane('XY').circle(0.157782/2).extrude(0.01)
circle1_loc = (0.424534,0,0)

Circle2 = cq.Workplane('XY').circle(0.196626/2).extrude(0.01)
circle2_loc = (-0.424534,0,0)

# Combine rect and circles to form the basic shape of the wrench
wrench = rect.extrude(0.1)

# Fillet the edges of the wrench
wrench = wrench.faces('>Z').fillet(0.1)

small_hole = wrench.faces('<Z').hole(0.094737/2)
big_hole = small_hole.faces('>Z').hole(0.196626/2)

# Save the result as an STL file
result = big_hole.val().exportStl('CoT.stl')
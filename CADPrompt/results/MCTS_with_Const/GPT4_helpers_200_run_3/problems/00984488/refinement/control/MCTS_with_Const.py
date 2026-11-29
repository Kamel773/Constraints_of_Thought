import cadquery as cq

square_side = 0.86802
semi_diameter = 0.86802
semi_radius = semi_diameter / 2.0
extrude_height = 0.152284

# Create a workplane
wp = cq.Workplane("XY")

# Draw the square
wp = wp.moveTo(-square_side/2, -square_side/2).rect(square_side, square_side)

# Draw the semicircle with its flat face aligned to the top edge of the square
# Semicircle center at (0, square_side/2)
wp = wp.moveTo(semi_radius, square_side/2) 
wp = wp.threePointArc((0, square_side/2 + semi_radius), (-semi_radius, square_side/2))
wp = wp.close()

# Extrude the combined 2D profile
result = wp.extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")

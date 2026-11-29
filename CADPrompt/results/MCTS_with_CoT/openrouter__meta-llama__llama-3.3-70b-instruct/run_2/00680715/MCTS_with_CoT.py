import cadquery as cq
# Define the outer diameter and height of the ring
outer_diameter = 1.5
height = 0.00656
# Calculate the diameter of the central hole
hole_diameter = outer_diameter - 2 * 0.203459
# Create a sketch for the ring
ring = cq.Workplane('XY').circle(outer_diameter / 2).extrude(height)
# Create a sketch for the central hole
hole = cq.Workplane('XY').circle(hole_diameter / 2).extrude(height)
# Subtract the hole from the ring to create the cylindrical ring
cylindrical_ring = ring.cut(hole)
# Extrude the cylindrical ring along the x-axis and position it
result = cq.Workplane('XY').add(cylindrical_ring).translate((0,0, height / 2))
# Refine the ring's edges and surfaces
result = result.faces().fillet(0.001)
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")
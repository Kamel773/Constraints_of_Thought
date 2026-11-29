import cadquery as cq

# Parameters
length = 0.75
width = 0.75
height = 0.1875
thickness = 0.25  # Thickness of the L arms

# Draw the outer square
outer = cq.Sketch().rect(length, width)
# Draw the inner cutout for the L shape
inner = cq.Sketch().rect(length - thickness, width - thickness).moved(cq.Location(cq.Vector(thickness / 2, thickness / 2)))
# Subtract the inner cutout from the outer shape
l_profile = outer - inner

# Create the 3D solid by extruding the L-shaped profile
result = cq.Workplane("XY").placeSketch(l_profile).extrude(height)

# Export the solid as STL
result.val().exportStl("MCTS_with_Const.stl")
from cadquery import cq

# Create a workplane at the origin
wp = cq.Workplane("XY").circle(0.75).extrude(0.20923)

# Save the result to an STL file
wp.val().exportStl("CoT.stl")
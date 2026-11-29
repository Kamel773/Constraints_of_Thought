from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.375).extrude(0.015611)

# Create a small circular hole in the top right corner
hole = (cq.Workplane("XY")
         .moveTo(0.75 - 0.09375/2 - 0.015625, 0.375 - 0.09375/2 - 0.015625)
         .circle(0.09375/2).extrude(0.015611))

# Subtract the hole from the main object
result = result.cut(hole)

# Export the result to an STL file
result.val().exportStl("ToT.stl")
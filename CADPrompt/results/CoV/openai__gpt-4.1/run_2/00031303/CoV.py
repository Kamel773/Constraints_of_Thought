import cadquery as cq

# Create the main rectangle, extrude it to make a solid
base = cq.Workplane('XY').rect(0.75, 0.75).extrude(0.16071)

# Create the circle as a solid, then move it into position, then extrude
circle = cq.Workplane('XY').center(0, -0.375).circle(0.375).extrude(0.16071)

# Union the base and the circle solid
result = base.union(circle)

# Drill the hole as before (remove invalid centerOption)
result = result.faces('>Z').workplane().center(0, -0.375).hole(0.267857, 0.16071)

# Export to STL
result.val().exportStl('CoV.stl')
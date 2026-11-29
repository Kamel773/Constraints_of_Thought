from cadquery import cq

# Create a new CAD query workspace
workplane = cq.Workplane('XY')

# Create the first rectangle
result = workplane.rect(0.75, 0.75).extrude(0.00195)

# Create the second rectangle and position it
result = result.union(workplane.moveTo(0.75, 0).rect(0.281257, 0.0625).extrude(0.00195))

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")
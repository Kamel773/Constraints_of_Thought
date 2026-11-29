import cadquery as cq

# Create the base rectangle and extrude
base = cq.Workplane('XY').center(0,0).rect(0.75, 0.75).extrude(0.16071)

# Create the cylindrical pad and extrude
cylinder = cq.Workplane('XY').center(0,0).circle(0.75/2).extrude(0.16071)

# Union the base and the cylinder
result = base.union(cylinder)

# Drill a hole through the combined solid
result = result.faces('<Z').workplane().hole(0.267857, 0.16071)

# Export the result as STL
result.val().exportStl('CoV.stl')
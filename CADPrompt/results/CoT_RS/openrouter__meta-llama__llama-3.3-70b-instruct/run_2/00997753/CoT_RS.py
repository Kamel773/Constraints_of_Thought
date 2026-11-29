from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.655147)

# Create a new workplane on the top surface of the extruded object
result = result.faces("<Z").workplane().rect(1.44759, 1.44759).extrude(0.655147)

# Fillet the edges of the object
result = result.faces("<Z").fillet(0.13103)

# Translate the object vertically by half the height of the extrusion
t = 0.655147 / 2
result = result.translate((0, 0, t))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")
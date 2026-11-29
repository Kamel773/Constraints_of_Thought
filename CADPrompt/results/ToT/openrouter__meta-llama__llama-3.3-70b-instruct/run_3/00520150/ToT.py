from cadquery import cq

# Create a new CADQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.75).extrude(0.1875)
result = result.faces("<Z").workplane().rect(0.75, 0.1875).extrude(0.1875)
result = result.faces("<Z").workplane().rect(0.1875, 0.75).extrude(0.1875)
result = result.faces("<X").workplane().rect(0.75, 0.1875).extrude(0.1875)
result = result.faces("<Y").workplane().rect(0.1875, 0.75).extrude(0.1875)
result = result.union(result.faces("<Z").workplane().rect(0.75, 0.75).extrude(0.1875))
result.val().exportStl("ToT.stl")
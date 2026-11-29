from cadquery import cq

cq = cq

# Create a new CADQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.3).extrude(0.15)  # Base of the U-shape
result = result.faces("<Z").workplane().rect(0.75, 0.3).extrude(0.3)  # Walls of the U-shape
result = result.faces("<Z").workplane().rect(0.75 + 0.45, 0.3).extrude(0.15)  # Top of the U-shape
result = result.val().exportStl("ToT.stl")
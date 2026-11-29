from cadquery import cq

# Create a new CADQuery assembly
pillar = cq.Workplane("XY").rect(0.307377, 0.307377).extrude(0.012295)

# Create a smaller rectangle centered at the same location
pillar = pillar.faces("<Z").workplane().rect(0.307377, 0.184426, centered=[True, True]).extrude(0.737705)

# Export the object as an STL file
pillar.val().exportStl("ToT.stl")
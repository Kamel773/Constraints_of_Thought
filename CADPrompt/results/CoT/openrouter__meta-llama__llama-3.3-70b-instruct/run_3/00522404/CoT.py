from cadquery import cq

# Create a new CadQuery object
pillar = cq.Workplane("XY").rect(0.307377, 0.307377).extrude(0.012295)

# Create a smaller rectangle centered at the same location
pillar = pillar.faces("+Y").workplane().rect(0.307377, 0.184426).extrude(0.737705)

# Save the object as an STL file
pillar.val().exportStl("CoT.stl")
from cadquery import cq

# Create a new CadQuery object
pillar = cq.Workplane("XZ")

# Create the square base
base = pillar.rect(0.307377, 0.307377).extrude(0.012295)

# Create the smaller rectangle for the main body
body = pillar.rect(0.307377, 0.184426).extrude(0.737705)

# Combine the base and the body to form the pillar
pillar = base.union(body)

# Save the result as an STL file
pillar.val().exportStl("CoT.stl")
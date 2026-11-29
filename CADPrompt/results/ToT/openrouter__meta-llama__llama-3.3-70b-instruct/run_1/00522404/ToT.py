from cadquery import cq

# Create a new CADQuery assembly
pillar = cq.Workplane("XZ").rect(0.307377, 0.307377).extrude(0.012295)

# Create the main body of the pillar
main_body = (cq.Workplane("XZ")
                 .rect(0.307377, 0.184426)  # smaller rectangle
                 .extrude(0.737705)  # significant extrusion along Y-axis
                 )

# Combine the base and the main body to form the pillar
pillar = pillar.union(main_body)

# Save the output as an STL file
pillar.val().exportStl("ToT.stl")
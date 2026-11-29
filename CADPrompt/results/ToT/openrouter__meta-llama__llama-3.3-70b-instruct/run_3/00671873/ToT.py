from cadquery import cq

cq = cq
# Create a new CAD query object
result = (cq.Workplane("XY")
           # Create the base level rectangle
           .rect(0.75, 0.658737)
           .extrude(0.284211)
           # Create the second step rectangle on top of the base
           .workplane(offset=0.284211)
           .rect(0.347368, 0.658737)
           .extrude(0.135789))

# Save the output as an STL file
result.val().exportStl("ToT.stl")
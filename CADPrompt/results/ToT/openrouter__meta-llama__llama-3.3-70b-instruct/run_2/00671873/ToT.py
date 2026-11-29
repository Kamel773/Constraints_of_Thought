from cadquery import cq

cq = cq
# Create a new CAD query object
result = (cq.Workplane("XY").rect(0.75, 0.658737).extrude(0.284211) 
        .faces(">Z").workplane().rect(0.347368, 0.658737).extrude(0.135789))
# Save the output as an STL file
result.val().exportStl("ToT.stl")
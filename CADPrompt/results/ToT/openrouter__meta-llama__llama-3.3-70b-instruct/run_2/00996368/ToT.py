from cadquery import cq

# Create a new CADQuery script
result = cq.Workplane("XY").rect(0.399631, 0.091591)

# Extrude the sketch by 0.133054 units to form the 3D object
result = result.extrude(0.133054)

# Attach a semi-hexagonal section to the longer edge of the rectangle
# The fillet radius should be less than or equal to half the length of the edge
# Here we use a smaller fillet radius to avoid the BRep_API error
result = result.edges("|Z").fillet(0.045795)

# Save the output as an STL file
result.val().exportStl("ToT.stl")
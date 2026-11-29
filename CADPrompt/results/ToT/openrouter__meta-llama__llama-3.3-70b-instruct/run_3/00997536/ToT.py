from cadquery import cq

cq = cq
# Create a new CADQuery assembly
result = (
    cq.Workplane("XY")
        # Create a sketch of a circle with the specified diameter
        .circle(0.494096)
        # Extrude the sketch to form the cylinder
        .extrude(0.75)
        # Create a sketch of the octagon on the cylinder
        .faces("<Z")
        .workplane(centerOption="CenterOfMass")
        .polygon(8, 0.39718)
        # Negatively extrude the sketch to create the octagonal hole
        .cutThruAll()
)
# Save the output as an STL file
result.val().exportStl("ToT.stl")
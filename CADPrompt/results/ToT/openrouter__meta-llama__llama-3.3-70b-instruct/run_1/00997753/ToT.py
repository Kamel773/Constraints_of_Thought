from cadquery import cq

# Create a new CADQuery assembly
assembly = cq.Assembly()

# Create a sketch of a square with rounded corners
result = (cq.Workplane("XY")
            .rect(1.5, 1.5)
            .fillet(0.157235)
            .extrude(0.655147)
            )

# Create a sketch of an inner square with rounded corners on the top surface
result = (result.faces("<Z")
            .workplane(centerOption="CenterOfMass")
            .rect(1.44759, 1.44759)
            .fillet(0.13103)
            .cutThruAll()
            )

# Translate the object vertically by half the height of the extrusion
total_height = 0.655147
result = result.translate((0, 0, -total_height/2))

# Export the result as an STL file
result.val().exportStl("ToT.stl")
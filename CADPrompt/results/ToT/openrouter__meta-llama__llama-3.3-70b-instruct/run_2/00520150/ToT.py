from cadquery import cq

def create_l_shape():
    # Create a new CADQuery assembly
    L_shape = (cq.Workplane("XY")
                 .rect(0.75, 0.75)
                 .extrude(0.1875)
                 .union(cq.Workplane("XY")
                        .rect(0.75, 0.1875)
                        .extrude(0.1875)
                        .translate((0, 0.5625, 0))))
    return L_shape

# Create the L shape and export it as an STL file
result = create_l_shape()
result.val().exportStl("ToT.stl")
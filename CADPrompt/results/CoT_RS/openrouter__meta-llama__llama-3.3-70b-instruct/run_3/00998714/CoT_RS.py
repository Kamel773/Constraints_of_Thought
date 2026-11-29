from cadquery import cq

def create_triangular_object():
    # Create a new CadQuery assembly
    obj = cq.Workplane('XY').polygon(3, 0.929516).extrude(0.3)
    # Cut out a semicircle from the bottom corner of the triangle
    diameter =0.619677
    radius = diameter / 2
    obj = obj.faces('<Z').workplane().moveTo(-0.464758, -0.80539).circle(radius).cutThruAll()
    return obj

# Save the output as an STL file
result = create_triangular_object()
result.val().exportStl("CoT_RS.stl")
from cadquery import cq

def create_triangle():
    # Create a new CadQuery assembly
    s = cq.Workplane("XY").moveTo(0, -0.475745).lineTo(0.475745, -0.475745).lineTo(-0.475745, -0.475745).close().extrude(0.11183)
    return s

t = create_triangle()
result = t.val().exportStl("ToT.stl")
from cadquery import cq

def create_trapezoidal_prism():
    # Create a new CadQuery assembly
    trapezoid = cq.Workplane("XY").moveTo(0.026423 - 0.747565, 0.191057).lineTo(0.026423 + 0.747565, 0.191057).lineTo(0.026423 + 0.455285, -0.191057).lineTo(0.026423 - 0.455285, -0.191057).close()
    # Extrude the trapezoid to form a prism
    prism = trapezoid.extrude(0.589754)
    return prism

t = create_trapezoidal_prism()
t.val().exportStl("CoT_RS.stl")
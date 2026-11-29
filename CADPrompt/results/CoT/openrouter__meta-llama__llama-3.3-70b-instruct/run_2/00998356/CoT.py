from cadquery import cq

def create_triangular_object():
    # Sketch the isosceles triangle
    triangle = (cq.Sketch()
                 .segment((0, 0), (0.595715, 0))
                 .segment((0.595715, 0), (1.19143, 0))
                 .segment((1.19143, 0), (0.595715, 0.85714))
                 .segment((0.595715, 0.85714), (0, 0), 'arc')
                 )
    # Round the edges of the two bottom corners of the triangle
    triangle = triangle.fillet(0.094286)
    # Cut off the top corner of the triangle with a straight line
    triangle = triangle.edges().filter(lambda e: e.Length > 1.0).fillet(-0.0714286)
    # Sketch small circular holes near each corner of the triangle
    holes = (cq.Sketch()
              .circle(0.047143, (0.047143, 0.047143))
              .circle(0.047143, (1.14429, 0.047143))
              )
    # Combine the triangle and holes sketches
    sketch = triangle.combine(holes)
    # Extrude the sketch to form the 3D object
    obj = sketch.extrude(0.085714)
    # Cut a rectangular section from the top flat edge
    obj = obj.faces().filter(lambda f: f.Center().z > 0.07).fillet(0.01)
    obj = obj.faces().filter(lambda f: f.Center().z > 0.07).rect(0.1, 0.05, (-0.05, -0.025))
    # Cut a cylindrical hole near the base center
    obj = obj.faces().filter(lambda f: f.Center().z < 0.01).hole(0.05)
    # Rotate and translate the final object to align and position it as required
    obj = obj.rotate((0, 0, 0), (0, 0, 1), 45)
    obj = obj.translate((0, 0, 0.5))
    return obj

result = create_triangular_object()
result.val().exportStl("CoT.stl")
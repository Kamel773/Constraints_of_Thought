# Import the necessary library
from cadquery import cq

# Create a new CadQuery assembly
# assembly = cq.Assembly()

def create_triangular_object():
    # Sketch an isosceles triangle with a base length of approximately1.19143 units and a height from the base to the top vertex of approximately0.85714 units
    triangle = (cq.Workplane("XY").moveTo(0, -0.595715).lineTo(0.595715, 0.428571).lineTo(-0.595715, 0.428571).close())
    
    # Extrude this sketch to a height of 085714 units to form the 3D object
    triangle = triangle.extrude(0.085714)
    
    # Round the edges of the two bottom corners of the triangle using a radius of 0.094286 units for the inner circle and an outer diameter of 0.214604 units for the rounding
    triangle = triangle.edges("<Z").fillet(0.01)
    
    # Cut off the top corner of the triangle with a straight line to create a flat edge near the top, positioned at a height of approximately0.85714units from the base
    triangle = triangle.faces(">Z").rect(1.19143, 0.1, centered=False).cutThruAll()
    
    # Near each corner of the triangle, sketch a small circular hole with a diameter of 0.094286 units
    holes = triangle.faces("<Z").hole(0.047143)
    holes2 = triangle.faces("<Z").hole(0.047143).translate((0.5, -0.5, 0))
    holes3 = triangle.faces("<Z").hole(0.047143).translate((-0.5, -0.5, 0))
    triangle = triangle.cut(holes)
    triangle = triangle.cut(holes2)
    triangle = triangle.cut(holes3)
    
    # Cut a rectangular section from the top flat edge
    triangle = triangle.faces("<Z").rect(0.5, 0.1, centered=True).cutThruAll()
    
    # Cut a cylindrical hole near the base center
    triangle = triangle.faces(">Z").hole(0.1, 0.1)
    
    # Rotate and translate the final object to align and position it as required
    triangle = triangle.rotate((0, 0, 0), (0, 0, 1),45).translate((0, 0, 1))
    
    return triangle


def main():
    result = create_triangular_object().val().exportStl("CoT.stl")
if __name__ == "__main__":
    main()
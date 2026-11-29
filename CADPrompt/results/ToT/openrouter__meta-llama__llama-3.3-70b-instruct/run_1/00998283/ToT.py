from cadquery import cq

def create_trapezoidal_prism():
    # Create a new CADQuery assembly
    trap = cq.Workplane("XY").moveTo(-0.15, -0.09375).lineTo(0.15, -0.09375).lineTo(0.1125, 0.09375).lineTo(-0.1125, 0.09375).close()
    # Extrude the trapezium to form the prism
    prism = trap.extrude(0.75)
    # Return the resulting 3D solid
    return prism

# Create and export the trapezoidal prism
result = create_trapezoidal_prism()
result.val().exportStl("ToT.stl")
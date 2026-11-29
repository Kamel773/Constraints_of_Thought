# Import the necessary library
from cadquery import cq


def create_trapezoid():
    # Define the base and top widths, height, and length of the trapezoid
    base_width = 0.767871
    top_width = 1.04978
    height = 0.576632
    length = 0.012814

    # Create a CadQuery workplane
    trapezoid = cq.Workplane("XY")

    # Draw the trapezoid shape on the workplane
    base_profile = trapezoid.rect(base_width, length).edges().fillet(0.001).wires()
    trapezoid = cq.Workplane("XY").rect(top_width, length).edges().fillet(0.001)
    top_profile = trapezoid.wires()
    trapezoid = cq.Workplane("XY").workplane(offset=0).loft([base_profile, top_profile])

    # Center and rotate the trapezoid for proper orientation
    trapezoid = trapezoid.translate((0, 0, -height / 2))
    trapezoid = trapezoid.rotate((0, 0, 0), (1, 0, 0), 90)

    # Additional translation adjustments as specified
    trapezoid = trapezoid.translate((0,0, height / 2))

    return trapezoid

result = create_trapezoid()
result.val().exportStl("CoT_RS.stl")
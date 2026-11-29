from cadquery import cq

def create_trapezoidal_prism():
    # Create a new CadQuery assembly
    trap = cq.Workplane('XY').rect(0.3, 0.1875).extrude(0.1)
    trap = trap.faces('<Z').fillet(0.01875)
    trap = trap.workplane(offset=0.1875).rect(0.225, 0.1875)
    # Create a list of profiles
    profiles = [trap.workplane(offset=0).rect(0.3, 0.1875), trap]
    # Extrude the trapezium by 0.75 units to form the prism
    prism = cq.Workplane().add(profiles).loft()
    return prism

# Create the trapezoidal prism and export it as an STL file
result = create_trapezoidal_prism().val().exportStl("CoT.stl")
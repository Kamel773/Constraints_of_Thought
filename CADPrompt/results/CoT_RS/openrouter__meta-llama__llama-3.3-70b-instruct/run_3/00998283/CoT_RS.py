from cadquery import cq

def create_trapezoidal_prism():
    # Create a new CadQuery assembly
    trap = cq.Workplane("XY")
    
    # Draw the trapezium shape
    trap = trap.rect(0.3, 0.1875).translate((0, -0.09375))
    trap_top = trap.newObject([cq.Workplane("XY").rect(0.225, 0.01).translate((0, 0.09375))])
    
    # Create the trapezoidal prism by extruding the trapezium shape
    trap = trap.extrude(0.75)
    trap_top = trap_top[0].extrude(0.75)
    
    # Union the two solids
    result = trap.union(trap_top)
    
    return result

# Create the trapezoidal prism and export it as an STL file
result = create_trapezoidal_prism().val().exportStl("CoT_RS.stl")
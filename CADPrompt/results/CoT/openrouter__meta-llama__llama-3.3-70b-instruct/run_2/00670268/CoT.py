from cadquery import cq

def create_cylindrical_object():
    # Create the large cylinder
    large_cylinder = cq.Workplane('XY').circle(0.235169).extrude(0.75)
    
    # Create the smaller cylinder
    smaller_cylinder = (cq.Workplane('XY')
                        .moveTo(0.247881, 0)
                        .circle(0.076271)
                        .extrude(0.082627))
    
    # Create the third cylinder
    third_cylinder = (cq.Workplane('XY')
                     .moveTo(0.247881, 0)
                     .circle(0.037991)
                     .extrude(0.190678))
    
    # Combine the cylinders
    assembly = large_cylinder.union(smaller_cylinder).union(third_cylinder)
    
    # Rotate the assembly
    rotated_assembly = assembly.rotate((0, 1, 0), (0, 0, 0), -90)
    
    return rotated_assembly

result = create_cylindrical_object()
result.val().exportStl("CoT.stl")
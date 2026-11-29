from cadquery import cq

def create_rectangular_object():
    # Create a rectangle with specific dimensions
    rect = cq.Workplane("XY").rect(0.74801, 0.00875).extrude(0.03125)
    
    # Add a small rectangular cutout towards the bottom right side of the original rectangle
    cutout = (
        cq.Workplane("XY")
        .rect(0.1625, 0.0125)
        .translate((0.01875 + 0.1625 / 2 - 0.74801 / 2, 0.00875 / 4 - 0.0125 / 2, 0))
        .extrude(-0.03125)
    )
    
    # Subtract the cutout from the original rectangle
    result = rect.cut(cutout)
    
    return result

# Save the output as an STL file
result = create_rectangular_object()
result.val().exportStl("ToT.stl")
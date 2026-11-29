from cadquery import cq

def create_open_box():
    # Create the base of the box
    base = cq.Workplane("XY").rect(0.440093, 0.143395).extrude(0.143395)
    
    # Create the walls of the box
    walls = (
        cq.Workplane("XY")
        .rect(0.440093, 0.143395)  # Outer rectangle
        .rect(0.382387, 0.721321)  # Inner rectangle
        .edges("<|Z").fillet(0.017381)  # Add a rounded edge to the inside corners
    )
    
    # Extrude the walls upwards
    walls = walls.extrude(0.131228)
    
    # Combine the base and walls
    box = base.union(walls)
    
    # Adjust the final position of the box
    box = box.translate((0.440093/2 - 0.030417, 0.143395/2 - 0.030417 + 0.001564, 0.143395/2))
    
    return box

# Save the output as an STL file
result = create_open_box().val().exportStl("CoT.stl")
from cadquery import cq


def create_open_box():
    # Create a rectangle for the base of the box
    base = cq.Workplane("XY").rect(0.440093, 0.143395).extrude(0.143395)
    
    # Create the walls of the box using two concentric rectangles
    outer_rect = cq.Workplane("XY").rect(0.440093, 0.143395)
    inner_rect = outer_rect.rect(0.382387, 0.085737)
    wall = (
        outer_rect
      .edges("<(not ((>X -0.219046) and (<X 0.219046) and (>Y -0.071697) and (<Y 0.071697)))>")
      .fillet(0.017381)
    )
    
    # Extrude the walls upwards
    walls = wall.extrude(0.131228)
    
    # Combine the base and walls
    box = base.union(walls)
    
    # Adjust the final position of the box
    box = box.translate((0.209686 - 0.030417, 0.071697 - 0.030417 + 0.001564, 0.071697))
    
    return box

# Save the output as an STL file
result = create_open_box().val().exportStl("CoT.stl")
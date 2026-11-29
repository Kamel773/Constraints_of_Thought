from cadquery import cq


def create_door_hinge():
    # Step 1: Sketch the larger rectangle in the X-Y plane
    larger_rect = cq.Workplane("XY").rect(0.416808, 0.033235).extrude(0.75)
    
    # Step 2: Extrude the larger rectangle to a height of 0.75 units
    larger_rect = larger_rect.faces("+Z").fillet(0.01)
    
    # Step 3: Sketch the smaller rectangle in the Y-Z plane
    smaller_rect = (
        cq.Workplane("XY")  # Change the workplane to XY
       .rect(0.065736, 0.211685)
       .extrude(-0.033235 / 2 - 0.0065309)
       .rotate((0, 0, 1), 90)  # Provide the angle of rotation
       .translate((0, 0.75 - 0.411987, 0))
    )
    
    # Step 4: Combine the larger and smaller rectangles to complete the door hinge model
    door_hinge = larger_rect.union(smaller_rect)
    
    return door_hinge

# Create the door hinge model and export it as an STL file
result = create_door_hinge().val().exportStl("MCTS.stl")
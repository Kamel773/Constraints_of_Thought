from cadquery import cq

def create_pedestal():
    # Create the base level rectangle
    base = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25)
    # Create the second level rectangle
    second_level = cq.Workplane("XY").rect(0.75 - 0.25, 0.5).extrude(0.25)
    # Create the third level rectangle
    third_level = cq.Workplane("XY").rect(0.75 - 0.25*2, 0.5).extrude(0.25)
    
    # Combine the three rectangles to form a closed shape
    profile = base.union(second_level).union(third_level)
    
    # Adjust the final position of the model by translating it
    pedestal = profile.translate((0.375, -0.25, -0.020659))
    
    return pedestal

# Create and export the 3D model
result = create_pedestal()
result.val().exportStl("CoT.stl")
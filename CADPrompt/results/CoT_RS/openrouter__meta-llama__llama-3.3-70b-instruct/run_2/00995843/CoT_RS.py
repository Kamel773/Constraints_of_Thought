from cadquery import cq

def create_tiered_cylinder():
    # Create a sketch of a circle with a diameter of 0.567213 units
    result = (cq.Workplane("XY").circle(0.283607).extrude(0.5625))
    # Draw another circle centered at the same point with half the diameter of the original circle
    result = (result.faces("<Z").workplane().circle(0.133011).extrude(0.1875))
    return result

# Save the output with .val().exportStl("CoT_RS.stl")
result = create_tiered_cylinder()
result.val().exportStl("CoT_RS.stl")
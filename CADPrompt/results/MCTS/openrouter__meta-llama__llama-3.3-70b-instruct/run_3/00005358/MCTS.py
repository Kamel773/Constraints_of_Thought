from cadquery import cq

def create_ring():
    # Create a sketch of a circle with an outer radius of 0.75 units and an inner radius of 0.72616 units
    ring = (cq.Workplane("XY")
              .circle(0.75).extrude(0.01463)
               - cq.Workplane("XY")
              .circle(0.72616).extrude(0.01463))
    # Save the output with.val().exportStl("MCTS.stl")
    ring.val().exportStl("MCTS.stl")

create_ring()
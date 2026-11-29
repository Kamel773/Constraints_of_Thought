from cadquery import cq

def create_ring():
    # Create a sketch of two concentric circles representing the outer and inner diameters of the ring.
    ring = (cq.Workplane("XY")
               .circle(1.5 / 2).circle(1.45232 / 2)
               .extrude(0.01463)
               )
    # Use the resulting solid to create the final ring by subtracting the inner cylinder from the outer cylinder.
    ring = ring.faces("<Z").fillet(0.01)
    # Position the ring at the desired coordinates in the 3D space to finalize its location.
    ring = ring.translate((0, 0, 0))
    return ring

def main():
    ring = create_ring()
    # Save the output with .val().exportStl("MCTS.stl")
    ring.val().exportStl("MCTS.stl")

if __name__ == '__main__':
    main()
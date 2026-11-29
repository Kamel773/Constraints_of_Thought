from cadquery import cq

def create_hexagonal_prism():
    # Create a workplane
    s = cq.Workplane("XY").circle(1.5 / (2 * np.sin(np.pi/6))).extrude(0.016238)
    # Create a hexagonal prism
    hex_prism = s.faces("<Z").wires().toPending().extrude(0.016238)
    # Save to STL file
    hex_prism.val().exportStl("ToT.stl")

import numpy as np
create_hexagonal_prism()
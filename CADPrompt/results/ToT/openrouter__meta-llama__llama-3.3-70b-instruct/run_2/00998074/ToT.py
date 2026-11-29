from cadquery import cq

cq = cq
# Sketch a circle with a diameter of 0.358436 units
result = (cq.Workplane("XY")
           .circle(0.358436 / 2).extrude(0.029536)
           # Sketch a long thin rectangle with a length of 0.192347 units, a width of 0.592709 units
           .workplane(offset=0.029536)
           .rect(0.192347, 0.592709, forConstruction=True)
           # Ensure the bottom of the rectangle touches the circle but isn't fully merged, overlapping by 0.02193 units
           .workplane(offset=-0.02193)
           .rect(0.192347, 0.592709).extrude((7 * 0.592709) + 0.02193 + 0.029536)
           # Create a small circular hole with a diameter of 0.052367 units, positioned 0.048552 units from the edge of the rectangle
           .faces("<Z")
           .workplane(offset=-(7 * 0.592709) - 0.02193 - 0.048552)
           .circle(0.052367 / 2).cutThruAll())

result.val().exportStl("ToT.stl")
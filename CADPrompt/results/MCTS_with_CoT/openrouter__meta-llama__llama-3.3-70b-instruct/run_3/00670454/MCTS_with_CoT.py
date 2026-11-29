import cadquery as cq
# Create a sketch of a rectangle with a length of 1.125 units and a width of 1.5 units.
result = cq.Workplane("XY").rect(1.125, 1.5)
# Extrude the base sketch to a height of 0.039474 units to create the rectangular solid.
result = result.extrude(0.039474)
# Create two circular holes on the left side of the rectangle, positioned at the top and bottom edges with specified diameters and insets.
result = (result
    .faces("<Z").workplane()
    .moveTo(0.108553, 0.098684)
    .circle(0.059211 / 2).cutThruAll()
    .moveTo(0.108553, 1.5 - 0.098684)
    .circle(0.059211 / 2).cutThruAll()
)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")
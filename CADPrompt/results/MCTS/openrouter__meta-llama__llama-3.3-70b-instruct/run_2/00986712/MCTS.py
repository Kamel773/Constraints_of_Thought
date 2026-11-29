from cadquery import cq

# Create a sketch of a rectangle with a length of 0.875 units and a width of 0.15 units.
result = cq.Workplane("XY").rect(0.875, 0.15)

# Round two corners of the same long edge of the rectangle with a fillet radius of 0.25 units.
result = result.fillet({"<X": 0.25, ">X": 0.25})

# Extrude the sketch with rounded corners to a height of 1.5 units.
result = result.extrude(1.5)

# Create two small, evenly-spaced circular holes on the same side as the rounded corners,
# with each hole having a diameter of 0.3 units and positioned close to one of the rounded corners,
# adjusted by a padding of approximately -0.639071 units to the length and height dimensions of the rectangle.
hole1 = cq.Workplane("XY").moveTo(-0.875/2 + 0.3/2 - 0.639071, 0.15/2).circle(0.3/2).extrude(-1.5)
hole2 = cq.Workplane("XY").moveTo(0.875/2 - 0.3/2 - 0.639071, 0.15/2).circle(0.3/2).extrude(-1.5)
result = result.cut(hole1).cut(hole2)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")
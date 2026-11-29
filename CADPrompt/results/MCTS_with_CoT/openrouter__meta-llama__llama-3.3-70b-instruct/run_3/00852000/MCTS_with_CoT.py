import cadquery as cq
# Create a square with a length and width of 0.830095 units as the base shape.
base_square = cq.Workplane('XY').rect(0.830095, 0.830095)
# Extrude the square base to a height of 0.1703531 units to create the solid foundation of the object.
solid_square = base_square.extrude(0.1703531)
# Cut a smaller square from the inside of the shape with dimensions 0.676879 units by 0.676879 units and a depth of 0.105467 units to create the hollowed section.
hollowed_square = solid_square.faces('<Z').rect(0.4150475 * 2, 0.4150475 * 2).cutBlind(-0.105467, True)
# Create a small circle with a diameter of 0.327945 units at the bottom center of the square and extrude it to a height of 0.105467 units.
small_circle = cq.Workplane('XY').moveTo(0, 0).circle(0.327945 / 2).extrude(0.105467)
# Create four smaller circles each with a diameter of 0.25606 units and a height of 0.094448 units.
smaller_circles = (
    cq.Workplane('XY').moveTo(-0.4150475 + 0.12803, -0.4150475 + 0.12803).circle(0.25606 / 2).extrude(0.094448) +
    cq.Workplane('XY').moveTo(0.4150475 - 0.12803, -0.4150475 + 0.12803).circle(0.25606 / 2).extrude(0.094448) +
    cq.Workplane('XY').moveTo(-0.4150475 + 0.12803, 0.4150475 - 0.12803).circle(0.25606 / 2).extrude(0.094448) +
    cq.Workplane('XY').moveTo(0.4150475 - 0.12803, 0.4150475 - 0.12803).circle(0.25606 / 2).extrude(0.094448)
)
# Combine all features
cq_object = hollowed_square.union(small_circle).union(smaller_circles)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
cq_object.val().exportStl("MCTS_with_CoT.stl")
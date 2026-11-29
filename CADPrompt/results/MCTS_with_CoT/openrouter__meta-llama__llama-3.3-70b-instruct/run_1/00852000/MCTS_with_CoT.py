import cadquery as cq
# Create a square with a length and width of 0.830095 units as the base shape.
base_square = cq.Workplane("XY").rect(0.830095, 0.830095)
# Extrude the square base to a height of 0.1703531 units to create the main solid shape.
main_solid = base_square.extrude(0.1703531)
# Hollow out the inside of the shape by cutting a smaller square from it, with dimensions 0.676879 units by 0.676879 units and a depth of 0.105467 units.
hollowed_solid = main_solid - cq.Workplane("XY").rect(0.676879, 0.676879).extrude(0.105467)
# Create a small circle with a diameter of 0.327945 units at the bottom center of the square and extrude it to a height of 0.105467 units.
bottom_circle = cq.Workplane("XY").circle(0.327945 / 2).extrude(0.105467)
# Create four smaller circles each with a diameter of 0.25606 units and a height of 0.094448 units.
small_circles = (
    cq.Workplane("XY").moveTo(0.830095 / 2 - 0.25606 / 2, 0.830095 / 2 - 0.25606 / 2).circle(0.25606 / 2).extrude(0.094448) +
    cq.Workplane("XY").moveTo(0.830095 / 2 - 0.25606 / 2, -0.830095 / 2 + 0.25606 / 2).circle(0.25606 / 2).extrude(0.094448) +
    cq.Workplane("XY").moveTo(-0.830095 / 2 + 0.25606 / 2, 0.830095 / 2 - 0.25606 / 2).circle(0.25606 / 2).extrude(0.094448) +
    cq.Workplane("XY").moveTo(-0.830095 / 2 + 0.25606 / 2, -0.830095 / 2 + 0.25606 / 2).circle(0.25606 / 2).extrude(0.094448)
)
# Combine all the features.
result = hollowed_solid + bottom_circle + small_circles
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")
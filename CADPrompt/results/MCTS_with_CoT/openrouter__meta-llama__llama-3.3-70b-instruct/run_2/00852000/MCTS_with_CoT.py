import cadquery as cq
# Create a square with a length and width of 0.830095 units as the base shape.
base_square = cq.Workplane('XY').rect(0.830095, 0.830095)
# Extrude the base square to a height of 0.1703531 units.
base_solid = base_square.extrude(0.1703531)
# Cut a smaller square from the inside of the shape with dimensions 0.676879 units by 0.676879 units and a depth of 0.105467 units.
hollowed_solid = base_solid.faces('>Z').rect(0.830095 - 0.07658, 0.830095 - 0.07658).cutBlind(-0.105467)
# Create a small circle with a diameter of 0.327945 units at the bottom of the square, centered, and extrude it to a height of 0.105467 units.
circular_feature = cq.Workplane('XY').circle(0.327945 / 2).extrude(0.105467)
# Create four smaller circles each with a diameter of 0.25606 units and a height of 0.094448 units.
small_circles = [
    cq.Workplane('XY').moveTo(0.830095 / 2 - 0.25606 / 2, 0.830095 / 2 - 0.25606 / 2).circle(0.25606 / 2).extrude(0.094448),
    cq.Workplane('XY').moveTo(-0.830095 / 2 + 0.25606 / 2, 0.830095 / 2 - 0.25606 / 2).circle(0.25606 / 2).extrude(0.094448),
    cq.Workplane('XY').moveTo(-0.830095 / 2 + 0.25606 / 2, -0.830095 / 2 + 0.25606 / 2).circle(0.25606 / 2).extrude(0.094448),
    cq.Workplane('XY').moveTo(0.830095 / 2 - 0.25606 / 2, -0.830095 / 2 + 0.25606 / 2).circle(0.25606 / 2).extrude(0.094448)
]
# Combine all the features into one solid.
result = hollowed_solid.union(circular_feature)
for circle in small_circles:
    result = result.union(circle)
result.val().exportStl("MCTS_with_CoT.stl")
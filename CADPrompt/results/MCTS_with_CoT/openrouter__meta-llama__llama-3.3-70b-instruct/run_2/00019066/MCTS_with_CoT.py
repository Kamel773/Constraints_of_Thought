import cadquery as cq
# Create a rectangle with a length of 0.345 units and a width of 0.0024 units as the base of the object.
base = cq.Workplane('XY').rect(0.345, 0.0024)
# Extrude the rectangle to a thickness of 0.0024 units to create the base solid.
base_solid = base.extrude(0.0024)
# Add a small rectangular rod at one corner of the rectangle, pointing upwards, with dimensions 0.00375 units by 0.75 units by 0.0075 units.
rod = cq.Workplane('XY').rect(0.00375, 0.75).extrude(0.0075)
# Combine the base solid and the rod.
result = base_solid.union(rod.translate((0, 0, 0.0024)))
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")
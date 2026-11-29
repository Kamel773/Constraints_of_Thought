import cadquery as cq
base_diameter = 0.681818
base_height = 0.681818
upper_diameter = 1.5
upper_height = 0.252273
fillet_radius = 0.05
result = (
    cq.Workplane("XY")
    .circle(base_diameter / 2).extrude(base_height)
    .faces("+Z")
    .workplane()
    .circle(upper_diameter / 2)
    .extrude(upper_height)
)
# Fillet the transition edge between the two cylinders:
# The correct selector for the edge at the transition is "<Z or similar
# Since the new extrusion is on top, the edge is at Z=base_height, select it with appropriate syntax.
# We can select the circle at the intersection using "<Z" to pick the lower edge on the Z faces.
result = result.edges("<Z").fillet(fillet_radius)
result.val().exportStl("MCTS_with_CoT.stl")